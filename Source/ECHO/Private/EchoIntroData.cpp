// Intro data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_intro_data.py
// Mirrors the Python directors: 6 chapters, 33 beats, 10 choice effects, 2 beat notes, 5 puzzle beats, 2 checklist beats, 1 shift beat
// (intro_beats.py BEATS / TRIGGERS / DIALOGUE /
// CHECKLISTS, dialogue.py CHOICE_EFFECTS after
// deepen/deepen3/deepen4.register(), puzzles.py
// PUZZLES after register(), game_state.py
// CHAPTER_MAP / INTRO_TO_TRIAL1).

#include "EchoIntroData.h"

const TMap<FName, FEchoIntroChapterSpec>& FEchoIntroData::GetChapters()
{
	static TMap<FName, FEchoIntroChapterSpec> Chapters = BuildChapters();
	return Chapters;
}

const TArray<FName>& FEchoIntroData::GetChapterOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("P")),
		FName(TEXT("1")),
		FName(TEXT("2")),
		FName(TEXT("3")),
		FName(TEXT("4")),
		FName(TEXT("5")),
	};
	return Order;
}

const FEchoIntroChapterSpec* FEchoIntroData::FindChapter(FName ChapterId)
{
	return GetChapters().Find(ChapterId);
}

const FEchoIntroChapterSpec* FEchoIntroData::FindChapterForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoIntroChapterSpec>& Pair : GetChapters())
	{
		if (Pair.Value.FindBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

const TArray<FEchoIntroChoiceEffect>& FEchoIntroData::GetChoiceEffects()
{
	static TArray<FEchoIntroChoiceEffect> Effects = BuildChoiceEffects();
	return Effects;
}

const FEchoIntroChoiceEffect* FEchoIntroData::FindChoiceEffect(FName BeatId, FName Tag)
{
	for (const FEchoIntroChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId && Effect.Tag == Tag)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TArray<FName> FEchoIntroData::GetChoiceTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoIntroChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			Tags.Add(Effect.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoIntroBeatNote>& FEchoIntroData::GetBeatNotes()
{
	static TArray<FEchoIntroBeatNote> Notes = BuildBeatNotes();
	return Notes;
}

const FEchoIntroBeatNote* FEchoIntroData::FindBeatNote(FName BeatId)
{
	for (const FEchoIntroBeatNote& Note : GetBeatNotes())
	{
		if (Note.BeatId == BeatId)
		{
			return &Note;
		}
	}
	return nullptr;
}

TMap<FName, FEchoIntroChapterSpec> FEchoIntroData::BuildChapters()
{
	TMap<FName, FEchoIntroChapterSpec> Chapters;
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("P"));
		Chapter.Name = FString(TEXT("The Unveiling"));
		Chapter.Map = FName(TEXT("L_Prologue_Gala"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.ReturnChapter = FName(TEXT("1"));
		Chapter.ReturnMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.HandoffMethod = NAME_None;
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P01"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("Red Carpet"));
			Beat.Objective = FString(TEXT("Walk the red carpet into the hall."));
			Beat.Trigger = FName(TEXT("TRG_P01_EnterHall"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Gala Hall, Rivers Industries, 7 PM. Three million people are about to watch you."));
			Beat.OnDone = FString(TEXT("The hall goes quiet as you reach the stage."));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P01a"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("The Press Pit"));
			Beat.Objective = FString(TEXT("Walk past the press pit. They are already shouting questions."));
			Beat.Trigger = FName(TEXT("TRG_P01a_PressPit"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Mara Voss, Lakemont Ledger: \"Dr. Rivers \u2014 is it safe?\" Ellis Marlow, board chair, steps in before you can answer."));
			Beat.OnDone = FString(TEXT("Marlow: \"Save it for the stage.\" The cameras keep flashing."));
			Beat.CheckpointLocation = FVector(1200.0, 1200.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P02"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("The Speech"));
			Beat.Objective = FString(TEXT("Give the speech. Hit the beats when the crowd is with you."));
			Beat.Trigger = FName(TEXT("TRG_P02_Podium"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Rivers: \"Throughout the existence of man, we have strived to become better...\""));
			Beat.OnDone = FString(TEXT("Rivers: \"...saving 1.35 million lives.\" The hall erupts."));
			Beat.CheckpointLocation = FVector(5050.0, -500.0, 110.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P02a"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("The Board Table"));
			Beat.Objective = FString(TEXT("Marlow corners you off-stage. Give him an answer."));
			Beat.Trigger = FName(TEXT("TRG_P02a_Board"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Marlow, low: \"The orders are in. Tell me we announce the full release tomorrow.\""));
			Beat.OnDone = FString(TEXT("Marlow nods. The board will remember what you said."));
			Beat.CheckpointLocation = FVector(4500.0, 800.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P03"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("The Reveal"));
			Beat.Objective = FString(TEXT("Point at the car. Unveil the Echo."));
			Beat.Trigger = FName(TEXT("TRG_P03_Reveal"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Rivers: \"I introduce to you... the Echo.\""));
			Beat.OnDone = FString(TEXT("Three million orders in less than an hour. (The assistant will tell you that next.)"));
			Beat.CheckpointLocation = FVector(5135.0, -500.0, 110.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P04"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("Backstage"));
			Beat.Objective = FString(TEXT("Walk the red carpet with the assistant. Set the board meeting."));
			Beat.Trigger = FName(TEXT("TRG_P04_Backstage"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Assistant: \"Great job out there. Three million orders in less than an hour.\""));
			Beat.OnDone = FString(TEXT("Assistant: \"Board meeting tomorrow, to announce the full release. Done.\""));
			Beat.CheckpointLocation = FVector(1200.0, -800.0, 0.0);
			Beat.CheckpointYaw = -90.0f;
			Beat.ReadsFlags.Add(FName(TEXT("board_announce_now")));
			Beat.ReadsFlags.Add(FName(TEXT("board_hold_release")));
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("P05"));
			Beat.ChapterId = FName(TEXT("P"));
			Beat.Name = FString(TEXT("Isabella"));
			Beat.Objective = FString(TEXT("Talk to Isabella. She is sick. She wants you to stay."));
			Beat.Trigger = FName(TEXT("TRG_P05_Isabella"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Prologue_Gala"));
			Beat.OnStart = FString(TEXT("Isabella (coughing): \"I could tell.\""));
			Beat.OnDone = FString(TEXT("Isabella: \"Go out there and show the world the man I fell in love with.\""));
			Beat.CheckpointLocation = FVector(4200.0, -1180.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("1"));
		Chapter.Name = FString(TEXT("The Ride Home"));
		Chapter.Map = FName(TEXT("L_Intro_RiversHome"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Isabella"));
		Chapter.ReturnChapter = FName(TEXT("2"));
		Chapter.ReturnMap = FName(TEXT("L_Intro_Funeral"));
		Chapter.HandoffMethod = NAME_None;
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("I01"));
			Beat.ChapterId = FName(TEXT("1"));
			Beat.Name = FString(TEXT("The Limo"));
			Beat.Objective = FString(TEXT("Ride home. Look out at Lakemont."));
			Beat.Trigger = FName(TEXT("TRG_I01_Limo"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Isabella rides home alone. The gala glows behind her."));
			Beat.OnDone = FString(TEXT("The limo pulls up. The house is dark."));
			Beat.CheckpointLocation = FVector(-300.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("I01a"));
			Beat.ChapterId = FName(TEXT("1"));
			Beat.Name = FString(TEXT("The Driver's Warning"));
			Beat.Objective = FString(TEXT("Eddie the driver saw something. Decide what to do with it."));
			Beat.Trigger = FName(TEXT("TRG_I01a_Driver"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Eddie, eyes on the mirror: \"Ma'am \u2014 a grey sedan. Two blocks back, since the gala.\""));
			Beat.OnDone = FString(TEXT("Isabella looks back. The street behind them is empty."));
			Beat.CheckpointLocation = FVector(100.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("I02"));
			Beat.ChapterId = FName(TEXT("1"));
			Beat.Name = FString(TEXT("Home Alone"));
			Beat.Objective = FString(TEXT("Put your things down. Then listen."));
			Beat.Trigger = FName(TEXT("TRG_I02_Hallway"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Earrings down. Purse down. Then - glass, from the other room."));
			Beat.OnDone = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(400.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("I02a"));
			Beat.ChapterId = FName(TEXT("1"));
			Beat.Name = FString(TEXT("The Heels"));
			Beat.Objective = FString(TEXT("Take your heels off. Keep one in your hand."));
			Beat.Trigger = FName(TEXT("TRG_I02a_Heels"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Heels off by the door. One stays in her hand."));
			Beat.OnDone = FString(TEXT("A heel is a weapon, if it has to be."));
			Beat.CheckpointLocation = FVector(600.0, 200.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("I03"));
			Beat.ChapterId = FName(TEXT("1"));
			Beat.Name = FString(TEXT("Glass"));
			Beat.Objective = FString(TEXT("Hide. Survive as long as you can."));
			Beat.Trigger = FName(TEXT("TRG_I03_Ambush"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Hide. Do not let them see you."));
			Beat.OnDone = FString(TEXT("Isabella is shot. The house goes quiet. (This cannot be changed. Not yet.)"));
			Beat.CheckpointLocation = FVector(900.0, 0.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("2"));
		Chapter.Name = FString(TEXT("Rain"));
		Chapter.Map = FName(TEXT("L_Intro_Funeral"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.ReturnChapter = FName(TEXT("3"));
		Chapter.ReturnMap = FName(TEXT("L_Intro_KillersHouse"));
		Chapter.HandoffMethod = NAME_None;
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R01"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("11 PM"));
			Beat.Objective = FString(TEXT("Come home. Open the door."));
			Beat.Trigger = FName(TEXT("TRG_R01_Door"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("11 PM. Rivers: \"Honey, I wish you were there, the rest of the night was amazing.\""));
			Beat.OnDone = FString(TEXT("He finds her. He goes to his knees."));
			Beat.CheckpointLocation = FVector(-300.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R01a"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("The Call"));
			Beat.Objective = FString(TEXT("Call Detective Okafor. Decide how much to tell him."));
			Beat.Trigger = FName(TEXT("TRG_R01a_Phone"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Rivers, on the hallway phone: \"Detective Okafor? It's Rivers. She's \u2014 she's gone.\""));
			Beat.OnDone = FString(TEXT("Okafor: \"Don't touch anything. I'm sending a car.\""));
			Beat.CheckpointLocation = FVector(400.0, 300.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R02"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("Rainy Funeral"));
			Beat.Objective = FString(TEXT("Give the eulogy. Choose what you say about her."));
			Beat.Trigger = FName(TEXT("TRG_R02_Casket"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_Funeral"));
			Beat.OnStart = FString(TEXT("Rain. Black umbrellas. The chapel in the fog."));
			Beat.OnDone = FString(TEXT("Rivers: \"I should have been there. I should have never let her convince me to stay.\""));
			Beat.CheckpointLocation = FVector(600.0, 0.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R02a"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("The Mourners"));
			Beat.Objective = FString(TEXT("Walk the cemetery path. Aunt Celia is waiting."));
			Beat.Trigger = FName(TEXT("TRG_R02a_Mourners"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_Funeral"));
			Beat.OnStart = FString(TEXT("Aunt Celia, holding an umbrella over both of you: \"She loved you, you know. Even when you worked too much.\""));
			Beat.OnDone = FString(TEXT("Celia: \"Then do what you have to. But come back to us.\""));
			Beat.CheckpointLocation = FVector(600.0, 400.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R03"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("The Board"));
			Beat.Objective = FString(TEXT("Link the evidence. Find who did this."));
			Beat.Trigger = FName(TEXT("TRG_R03_Board"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("News 11: two men, armed and dangerous. No leads. Yet."));
			Beat.OnDone = FString(TEXT("The algorithm has them. An address. Tonight."));
			Beat.CheckpointLocation = FVector(1600.0, -650.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("driver_warned")));
			Beat.ReadsFlags.Add(FName(TEXT("driver_dismissed")));
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = FName(TEXT("board"));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("R03a"));
			Beat.ChapterId = FName(TEXT("2"));
			Beat.Name = FString(TEXT("The Tip Line"));
			Beat.Objective = FString(TEXT("Link each tip-line caller to what they saw."));
			Beat.Trigger = FName(TEXT("TRG_R03a_TipLine"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("The tip line rang all night. Three callers. Three pieces that fit."));
			Beat.OnDone = FString(TEXT("The sedan, the gloves, the propped gate. They cased her. It was never random."));
			Beat.CheckpointLocation = FVector(1700.0, -650.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = FName(TEXT("tipline"));
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("3"));
		Chapter.Name = FString(TEXT("The Algorithm"));
		Chapter.Map = FName(TEXT("L_Intro_KillersHouse"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.ReturnChapter = FName(TEXT("4"));
		Chapter.ReturnMap = FName(TEXT("L_Intro_RiversHome"));
		Chapter.HandoffMethod = NAME_None;
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A01"));
			Beat.ChapterId = FName(TEXT("3"));
			Beat.Name = FString(TEXT("Night Drive"));
			Beat.Objective = FString(TEXT("Drive to their house. Do not be seen."));
			Beat.Trigger = FName(TEXT("TRG_A01_Street"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_KillersHouse"));
			Beat.OnStart = FString(TEXT("Gloves on. Gun in the glove box. Drive."));
			Beat.OnDone = FString(TEXT("Parked. The TV is on inside."));
			Beat.CheckpointLocation = FVector(-400.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A02"));
			Beat.ChapterId = FName(TEXT("3"));
			Beat.Name = FString(TEXT("Sneak In"));
			Beat.Objective = FString(TEXT("Get inside without being heard."));
			Beat.Trigger = FName(TEXT("TRG_A02_LivingRoom"));
			Beat.Mechanic = FString(TEXT("stealth"));
			Beat.Map = FName(TEXT("L_Intro_KillersHouse"));
			Beat.OnStart = FString(TEXT("Around the side. The back door is ajar."));
			Beat.OnDone = FString(TEXT("Inside. They are watching TV."));
			Beat.CheckpointLocation = FVector(1200.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ReadsFlags.Add(FName(TEXT("police_told")));
			Beat.ReadsFlags.Add(FName(TEXT("police_held_back")));
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A02a"));
			Beat.ChapterId = FName(TEXT("3"));
			Beat.Name = FString(TEXT("The Back Window"));
			Beat.Objective = FString(TEXT("Look through the back window before you go in."));
			Beat.Trigger = FName(TEXT("TRG_A02a_Window"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_KillersHouse"));
			Beat.OnStart = FString(TEXT("Through the back window: cash on the table, a gun on the couch. They are not afraid of anyone."));
			Beat.OnDone = FString(TEXT("Now you know what they are."));
			Beat.CheckpointLocation = FVector(1300.0, -700.0, 0.0);
			Beat.CheckpointYaw = -90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A03"));
			Beat.ChapterId = FName(TEXT("3"));
			Beat.Name = FString(TEXT("The Shooting"));
			Beat.Objective = FString(TEXT("Do it."));
			Beat.Trigger = FName(TEXT("TRG_A03_Shot"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.Map = FName(TEXT("L_Intro_KillersHouse"));
			Beat.OnStart = FString(TEXT("Rivers' hands shake. Three shots."));
			Beat.OnDone = FString(TEXT("It did not fulfil his grief. It did nothing."));
			Beat.CheckpointLocation = FVector(1600.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("A04"));
			Beat.ChapterId = FName(TEXT("3"));
			Beat.Name = FString(TEXT("Cover-Up"));
			Beat.Objective = FString(TEXT("Leave nothing. Casings, gasoline, stove, candle."));
			Beat.Trigger = FName(TEXT("TRG_A04_Candle"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_KillersHouse"));
			Beat.OnStart = FString(TEXT("Casings in the pocket. Gasoline on the bodies."));
			Beat.OnDone = FString(TEXT("The candle is lit. Walk out. Do not look back."));
			Beat.CheckpointLocation = FVector(1900.0, 500.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = FName(TEXT("cover_up"));
			Beat.ChecklistLabels.Add(FString(TEXT("Pocket the casings")));
			Beat.ChecklistLabels.Add(FString(TEXT("Pour the gasoline")));
			Beat.ChecklistLabels.Add(FString(TEXT("Turn on the gas stove")));
			Beat.ChecklistLabels.Add(FString(TEXT("Light the candle")));
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("4"));
		Chapter.Name = FString(TEXT("Paper"));
		Chapter.Map = FName(TEXT("L_Intro_RiversHome"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.ReturnChapter = FName(TEXT("5"));
		Chapter.ReturnMap = FName(TEXT("L_Intro_Lab"));
		Chapter.HandoffMethod = NAME_None;
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T01"));
			Beat.ChapterId = FName(TEXT("4"));
			Beat.Name = FString(TEXT("Time Is Like Paper"));
			Beat.Objective = FString(TEXT("Tear the photo. See it."));
			Beat.Trigger = FName(TEXT("TRG_T01_Tear"));
			Beat.Mechanic = FString(TEXT("hold"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Rivers: \"Holy SHIT. I DID IT.\""));
			Beat.OnDone = FString(TEXT("Time can be torn. And changed."));
			Beat.CheckpointLocation = FVector(1600.0, -650.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T02"));
			Beat.ChapterId = FName(TEXT("4"));
			Beat.Name = FString(TEXT("The Formula"));
			Beat.Objective = FString(TEXT("Work the formula. Fill the whiteboard."));
			Beat.Trigger = FName(TEXT("TRG_T02_Whiteboard"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("The whiteboard fills, fast and frantic."));
			Beat.OnDone = FString(TEXT("A theory. It needs one person to believe it."));
			Beat.CheckpointLocation = FVector(1600.0, -650.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = FName(TEXT("formula"));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T02a"));
			Beat.ChapterId = FName(TEXT("4"));
			Beat.Name = FString(TEXT("The Drawer"));
			Beat.Objective = FString(TEXT("Open the drawer. Pick the thing that proves the tear worked."));
			Beat.Trigger = FName(TEXT("TRG_T02a_Drawer"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("The drawer holds three things. Only one of them changed when the photo tore."));
			Beat.OnDone = FString(TEXT("The torn edge glows, faintly, along the tear. It worked. It really worked."));
			Beat.CheckpointLocation = FVector(1500.0, -500.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = FName(TEXT("drawer"));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T03"));
			Beat.ChapterId = FName(TEXT("4"));
			Beat.Name = FString(TEXT("Harvard"));
			Beat.Objective = FString(TEXT("Convince Professor Witmore."));
			Beat.Trigger = FName(TEXT("TRG_T03_Witmore"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Professor Witmore: \"I am surprised to see you after so long. I am sorry about your wife.\""));
			Beat.OnDone = FString(TEXT("Witmore: \"This could work. But tread carefully.\""));
			Beat.CheckpointLocation = FVector(1600.0, 650.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T03a"));
			Beat.ChapterId = FName(TEXT("4"));
			Beat.Name = FString(TEXT("The Walk to Harvard"));
			Beat.Objective = FString(TEXT("Walk with Witmore to the window. Hear the cost."));
			Beat.Trigger = FName(TEXT("TRG_T03a_Walk"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_RiversHome"));
			Beat.OnStart = FString(TEXT("Witmore walks with you to the window. \"If this works, Rivers \u2014 you will not be the same man who comes back.\""));
			Beat.OnDone = FString(TEXT("Witmore: \"Then build it. And tread carefully.\""));
			Beat.CheckpointLocation = FVector(1900.0, 650.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	{
		FEchoIntroChapterSpec Chapter;
		Chapter.ChapterId = FName(TEXT("5"));
		Chapter.Name = FString(TEXT("Project Isabella"));
		Chapter.Map = FName(TEXT("L_Intro_Lab"));
		Chapter.EntryState = ETimelineState::S0;
		Chapter.PlayAs = FString(TEXT("Rivers"));
		Chapter.ReturnChapter = FName(TEXT("6"));
		Chapter.ReturnMap = FName(TEXT("L_Trial1_Riverside2008"));
		Chapter.HandoffMethod = FName(TEXT("handoff_intro_to_trial1"));
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("S01"));
			Beat.ChapterId = FName(TEXT("5"));
			Beat.Name = FString(TEXT("The Lab"));
			Beat.Objective = FString(TEXT("Build the machine. No mistakes."));
			Beat.Trigger = FName(TEXT("TRG_S01_Ring"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_Lab"));
			Beat.OnStart = FString(TEXT("A laboratory with no windows. A ring, half built. Project Isabella."));
			Beat.OnDone = FString(TEXT("The ring spins. It holds."));
			Beat.CheckpointLocation = FVector(500.0, 900.0, 0.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistKey = FName(TEXT("build_lab"));
			Beat.ChecklistLabels.Add(FString(TEXT("Seat the ring component")));
			Beat.ChecklistLabels.Add(FString(TEXT("Run the cables")));
			Beat.ChecklistLabels.Add(FString(TEXT("Calibrate the portal")));
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("S01a"));
			Beat.ChapterId = FName(TEXT("5"));
			Beat.Name = FString(TEXT("The Crew"));
			Beat.Objective = FString(TEXT("Brief the crew. Decide what they get to know."));
			Beat.Trigger = FName(TEXT("TRG_S01a_Crew"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_Lab"));
			Beat.OnStart = FString(TEXT("Priya, at the control desk: \"Boss. What is this machine actually for?\""));
			Beat.OnDone = FString(TEXT("Owen: \"...Right. Whatever you say, boss.\" The crew goes back to work."));
			Beat.CheckpointLocation = FVector(800.0, 900.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("S02"));
			Beat.ChapterId = FName(TEXT("5"));
			Beat.Name = FString(TEXT("The Objection"));
			Beat.Objective = FString(TEXT("Hear her out. Then decide."));
			Beat.Trigger = FName(TEXT("TRG_S02_Cage"));
			Beat.Mechanic = FString(TEXT("dialogue"));
			Beat.Map = FName(TEXT("L_Intro_Lab"));
			Beat.OnStart = FString(TEXT("Assistant: \"I will not allow you to do this. I quit.\""));
			Beat.OnDone = FString(TEXT("Rivers: \"Guards. Detain her.\" No more objections."));
			Beat.CheckpointLocation = FVector(1900.0, 900.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ReadsFlags.Add(FName(TEXT("promise_justice")));
			Beat.ReadsFlags.Add(FName(TEXT("promise_remember")));
			Beat.ReadsFlags.Add(FName(TEXT("crew_told_truth")));
			Beat.ReadsFlags.Add(FName(TEXT("crew_told_cover")));
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("S03"));
			Beat.ChapterId = FName(TEXT("5"));
			Beat.Name = FString(TEXT("Choose the Target"));
			Beat.Objective = FString(TEXT("Pick the test target. John Cortaz."));
			Beat.Trigger = FName(TEXT("TRG_S03_File"));
			Beat.Mechanic = FString(TEXT("objective"));
			Beat.Map = FName(TEXT("L_Intro_Lab"));
			Beat.OnStart = FString(TEXT("A low-life criminal named John Cortaz robbed a bodega on January 22, 2010, and killed the owner."));
			Beat.OnDone = FString(TEXT("Rivers: \"Perfect. We shall initiate Trial 1 tomorrow.\""));
			Beat.CheckpointLocation = FVector(2100.0, 0.0, 0.0);
			Beat.CheckpointYaw = 180.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = FName(TEXT("target"));
			Chapter.Beats.Add(Beat);
		}
		{
			FEchoIntroBeatSpec Beat;
			Beat.BeatId = FName(TEXT("S04"));
			Beat.ChapterId = FName(TEXT("5"));
			Beat.Name = FString(TEXT("Into Trial 1"));
			Beat.Objective = FString(TEXT("Suit up. Walk into the portal."));
			Beat.Trigger = FName(TEXT("TRG_S04_Portal"));
			Beat.Mechanic = FString(TEXT("shift"));
			Beat.Map = FName(TEXT("L_Intro_Lab"));
			Beat.OnStart = FString(TEXT("Suits on. Suppressed pistols. Hidden cameras on the caps."));
			Beat.OnDone = FString(TEXT("TRIAL 1 BEGINS. January 22, 2008."));
			Beat.CheckpointLocation = FVector(1200.0, 0.0, 0.0);
			Beat.CheckpointYaw = 90.0f;
			Beat.ChecklistKey = NAME_None;
			Beat.PuzzleKey = NAME_None;
			Chapter.Beats.Add(Beat);
		}
		Chapters.Add(Chapter.ChapterId, Chapter);
	}
	return Chapters;
}

TArray<FEchoIntroChoiceEffect> FEchoIntroData::BuildChoiceEffects()
{
	TArray<FEchoIntroChoiceEffect> Effects;
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("I01a"));
		Choice.Tag = FName(TEXT("dismiss"));
		Choice.Flag = FName(TEXT("driver_dismissed"));
		Choice.Followup = FString(TEXT("Eddie lets it go. The grey sedan stays off the board."));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("I01a"));
		Choice.Tag = FName(TEXT("warn"));
		Choice.Flag = FName(TEXT("driver_warned"));
		Choice.Followup = FString(TEXT("Eddie will tell Rivers first thing. The grey sedan is on the board now."));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("P02a"));
		Choice.Tag = FName(TEXT("announce"));
		Choice.Flag = FName(TEXT("board_announce_now"));
		Choice.Followup = FString(TEXT("Marlow: \"Tomorrow. The board will hold you to that.\""));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("P02a"));
		Choice.Tag = FName(TEXT("hold"));
		Choice.Flag = FName(TEXT("board_hold_release"));
		Choice.Followup = FString(TEXT("Marlow: \"A review. The board will not forget you asked for one.\""));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("R01a"));
		Choice.Tag = FName(TEXT("guarded"));
		Choice.Flag = FName(TEXT("police_held_back"));
		Choice.Followup = FString(TEXT("Okafor waits. No car tonight."));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("R01a"));
		Choice.Tag = FName(TEXT("open"));
		Choice.Flag = FName(TEXT("police_told"));
		Choice.Followup = FString(TEXT("Okafor sends a car. It will pass the killers' house tonight."));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("R02a"));
		Choice.Tag = FName(TEXT("remember"));
		Choice.Flag = FName(TEXT("promise_remember"));
		Choice.Followup = FString(TEXT("Celia: \"She would want you to live. Remember that too.\""));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("R02a"));
		Choice.Tag = FName(TEXT("vow"));
		Choice.Flag = FName(TEXT("promise_justice"));
		Choice.Followup = FString(TEXT("Celia: \"Then find them. But come back to us.\""));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("S01a"));
		Choice.Tag = FName(TEXT("cover"));
		Choice.Flag = FName(TEXT("crew_told_cover"));
		Choice.Followup = FString(TEXT("Owen: \"...A propulsion test. Sure.\" The crew is not fooled, but they work."));
		Effects.Add(Choice);
	}
	{
		FEchoIntroChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("S01a"));
		Choice.Tag = FName(TEXT("honest"));
		Choice.Flag = FName(TEXT("crew_told_truth"));
		Choice.Followup = FString(TEXT("Priya: \"Then we build it right. No shortcuts.\""));
		Effects.Add(Choice);
	}
	return Effects;
}

TArray<FEchoIntroBeatNote> FEchoIntroData::BuildBeatNotes()
{
	TArray<FEchoIntroBeatNote> Notes;
	{
		FEchoIntroBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("I03"));
		BeatNote.Note = FString(TEXT("Scripted loss: Isabella is shot after 8 s of hiding. This cannot be changed \u2014 not yet."));
		Notes.Add(BeatNote);
	}
	{
		FEchoIntroBeatNote BeatNote;
		BeatNote.BeatId = FName(TEXT("S04"));
		BeatNote.Note = FString(TEXT("The portal opens. Trial 1 begins \u2014 January 22, 2008."));
		Notes.Add(BeatNote);
	}
	return Notes;
}
