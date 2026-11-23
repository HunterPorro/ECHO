// Trials data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_trials_data.py
// Mirrors the Python directors: 7 trials, 169 beats, 68 choice effects, 8 fail states
// (trial1_beats.py BEATS / TRIGGERS / DIALOGUE,
// trials_beats.py CHAPTERS / BEATS / TRIGGERS /
// DIALOGUE / CHECKLIST / FAIL_STATES / RETURN_TO,
// dialogue.py CHOICE_EFFECTS after deepen/deepen3/
// deepen4.register(), trials_difficulty.py
// DIFFICULTY, game_state.py CHAPTER_MAP + handoffs).

#include "EchoTrialsData.h"

const TMap<FName, FEchoTrialSpec>& FEchoTrialsData::GetTrials()
{
	static TMap<FName, FEchoTrialSpec> Trials = BuildTrials();
	return Trials;
}

const TArray<FName>& FEchoTrialsData::GetTrialOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("T1")),
		FName(TEXT("T2")),
		FName(TEXT("T3")),
		FName(TEXT("T4")),
		FName(TEXT("T5")),
		FName(TEXT("T6")),
		FName(TEXT("T7")),
	};
	return Order;
}

const FEchoTrialSpec* FEchoTrialsData::FindTrial(FName TrialId)
{
	return GetTrials().Find(TrialId);
}

const FEchoTrialSpec* FEchoTrialsData::FindTrialForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoTrialSpec>& Pair : GetTrials())
	{
		if (Pair.Value.FindBeat(BeatId))
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

FName FEchoTrialsData::GetChapterForTrial(FName TrialId)
{
	const FEchoTrialSpec* Spec = FindTrial(TrialId);
	return Spec ? Spec->ChapterId : NAME_None;
}

FName FEchoTrialsData::GetTrialForChapter(FName ChapterId)
{
	for (const TPair<FName, FEchoTrialSpec>& Pair : GetTrials())
	{
		if (Pair.Value.ChapterId == ChapterId)
		{
			return Pair.Key;
		}
	}
	return NAME_None;
}

bool FEchoTrialsData::IsBeatOfTrial(FName TrialId, FName BeatId)
{
	const FString Trial = TrialId.ToString();
	const FString Beat = BeatId.ToString();
	if (Trial == TEXT("T1"))
	{
		// save_convert.py TRIAL_PREFIXES: ^B\d{2}$ —
		// B01..B12 only. The suffixed beats (B01a,
		// B12a) do NOT count toward Trial 1 progress.
		return Beat.Len() == 3 && Beat.StartsWith(TEXT("B"))
			&& FChar::IsDigit(Beat[1]) && FChar::IsDigit(Beat[2]);
	}
	// T2..T7: ^TnB\. — every beat of the trial counts.
	return Beat.StartsWith(Trial + TEXT("B."));
}

const TArray<FEchoTrialChoiceEffect>& FEchoTrialsData::GetChoiceEffects()
{
	static TArray<FEchoTrialChoiceEffect> Effects = BuildChoiceEffects();
	return Effects;
}

const FEchoTrialChoiceEffect* FEchoTrialsData::FindChoiceEffect(FName BeatId, FName Tag)
{
	for (const FEchoTrialChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId && Effect.Tag == Tag)
		{
			return &Effect;
		}
	}
	return nullptr;
}

TArray<FName> FEchoTrialsData::GetChoiceTags(FName BeatId)
{
	TArray<FName> Tags;
	for (const FEchoTrialChoiceEffect& Effect : GetChoiceEffects())
	{
		if (Effect.BeatId == BeatId)
		{
			Tags.Add(Effect.Tag);
		}
	}
	return Tags;
}

const TArray<FEchoTrialFailState>& FEchoTrialsData::GetFailStates()
{
	static TArray<FEchoTrialFailState> States = BuildFailStates();
	return States;
}

const FEchoTrialFailState* FEchoTrialsData::FindFailState(FName BeatId)
{
	for (const FEchoTrialFailState& State : GetFailStates())
	{
		if (State.BeatId == BeatId)
		{
			return &State;
		}
	}
	return nullptr;
}

TMap<FName, FEchoTrialSpec> FEchoTrialsData::BuildTrials()
{
	TMap<FName, FEchoTrialSpec> Trials;
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T1"));
		Trial.ChapterId = FName(TEXT("6"));
		Trial.Name = FString(TEXT("Trial 1"));
		Trial.Map = FName(TEXT("L_Trial1_Riverside2008"));
		Trial.EntryState = ETimelineState::S0;
		Trial.PlayAs = FString(TEXT("Rivers (+Tyler, John)"));
		Trial.ReturnChapter = FName(TEXT("7"));
		Trial.ReturnMap = FName(TEXT("L_Hub_Lakemont"));
		Trial.ReturnState = ETimelineState::S1;
		Trial.OpenFlag = NAME_None;
		Trial.CompleteFlag = FName(TEXT("trial1_complete"));
		Trial.DetourChapter = FName(TEXT("6b"));
		Trial.DetourMap = FName(TEXT("L_Trial2_Riverside1978"));
		Trial.DetourFromBeat = FName(TEXT("B12"));
		Trial.ShiftBeatId = FName(TEXT("B11"));
		Trial.ShiftFrom = ETimelineState::S0;
		Trial.ShiftTo = ETimelineState::S1;
		Trial.ShiftSeconds = 11.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The kill: one shot at Cortaz in a house with two armed robbers, and the stealth through the apartment to reach him \u2014 no second chance in the fiction."));
		Trial.Difficulty.Skill = FString(TEXT("Stealth and timing \u2014 wait for the patrol gap, move on the stairwell."));
		Trial.Difficulty.RetryFrom = FName(TEXT("B08"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("S04"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail B08 and you restart B08 \u2014 the robbers hear you and the apartment resets. Quit without a quick-save and you resume at the intro autosave S04, the whole of Trial 1 again."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B01"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Arrival"));
			Beat.Objective = FString(TEXT("Hide the suits."));
			Beat.Trigger = FName(TEXT("TRG_B01_HideSuits"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) at the dumpster"));
			Beat.OnStart = FString(TEXT("January 22, 2008. Riverside, Lakemont. The portal folds shut behind you."));
			Beat.OnDone = FString(TEXT("Suits in the dumpster. Caps on. Just three guys in an alley."));
			Beat.ScriptRef = FString(TEXT("p.10 'they look back, the portal disappears'"));
			Beat.CheckpointLocation = FVector(-2550.0, 3650.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B01a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Portal Dies"));
			Beat.Objective = FString(TEXT("Watch the portal fold shut behind you."));
			Beat.Trigger = FName(TEXT("TRG_B01a_PortalDies"));
			Beat.Mechanic = FString(TEXT("walk; the portal shrinks behind you"));
			Beat.OnStart = FString(TEXT("The portal folds shut. No way back except forward."));
			Beat.OnDone = FString(TEXT("Three guys in an alley. Two years before the robbery."));
			Beat.ScriptRef = FString(TEXT("p.10 'they look back, the portal disappears' (expanded)"));
			Beat.CheckpointLocation = FVector(-2550.0, 3400.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B02"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Alley"));
			Beat.Objective = FString(TEXT("Find the street."));
			Beat.Trigger = FName(TEXT("TRG_B02_AlleyMouth"));
			Beat.Mechanic = FString(TEXT("traverse (optional high route: fire escape)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Cutler Street. Two years before the robbery."));
			Beat.ScriptRef = FString(TEXT("p.10 'walk to the address'"));
			Beat.CheckpointLocation = FVector(-2550.0, 3100.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B02a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Under the El"));
			Beat.Objective = FString(TEXT("Walk under the El. A train passes overhead."));
			Beat.Trigger = FName(TEXT("TRG_B02a_El"));
			Beat.Mechanic = FString(TEXT("walk; the train rumbles over you"));
			Beat.OnStart = FString(TEXT("A train rattles overhead. Nobody on it is looking down."));
			Beat.OnDone = FString(TEXT("The train is gone. Cutler Street is ahead."));
			Beat.ScriptRef = FString(TEXT("p.10 the El over Cutler (expanded)"));
			Beat.CheckpointLocation = FVector(-2550.0, 2000.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B03"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Blend In"));
			Beat.Objective = FString(TEXT("Walk to the corner. Keep your head down."));
			Beat.Trigger = FName(TEXT("TRG_B03_Corner"));
			Beat.Mechanic = FString(TEXT("low-profile walk zone; a beat cop watches the crossing"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT(""));
			Beat.ScriptRef = FString(TEXT("p.10 'trying not to draw attention to themselves'"));
			Beat.CheckpointLocation = FVector(-2550.0, 1000.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B03a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Beat Cop"));
			Beat.Objective = FString(TEXT("The officer is looking at you. Answer him with your face."));
			Beat.Trigger = FName(TEXT("TRG_B03a_Cop"));
			Beat.Mechanic = FString(TEXT("dialogue: nod, or look away (sets a flag the Lucky Star reads)"));
			Beat.OnStart = FString(TEXT("The officer's eyes sweep the crossing \u2014 and stop on the three of you."));
			Beat.OnDone = FString(TEXT("He moves on. For now."));
			Beat.ScriptRef = FString(TEXT("p.10 the officer at the crossing (expanded)"));
			Beat.CheckpointLocation = FVector(-1150.0, 640.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B04"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Lucky Star"));
			Beat.Objective = FString(TEXT("Cross Delancey."));
			Beat.Trigger = FName(TEXT("TRG_B04_LuckyStar"));
			Beat.Mechanic = FString(TEXT("walk past (eye-contact beat)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The owner looks up from his broom. His boy waves at you. Two years from today..."));
			Beat.ScriptRef = FString(TEXT("p.10 'eye contact with the owner and his son'"));
			Beat.CheckpointLocation = FVector(-900.0, 640.0, 15.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("cop_nodded")));
			Beat.ReadsFlags.Add(FName(TEXT("cop_wary")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B04a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Boy Waves"));
			Beat.Objective = FString(TEXT("The boy waves. Wave back, or keep walking."));
			Beat.Trigger = FName(TEXT("TRG_B04a_Boy"));
			Beat.Mechanic = FString(TEXT("walk; the boy at the produce stand"));
			Beat.OnStart = FString(TEXT("The boy waves at you \u2014 big, open, unbothered."));
			Beat.OnDone = FString(TEXT("His father pulls him inside \u2014 gently. Two years from today, this shop is a crime scene."));
			Beat.ScriptRef = FString(TEXT("p.10 the owner's son (expanded)"));
			Beat.CheckpointLocation = FVector(1100.0, 900.0, 15.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B05"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Address"));
			Beat.Objective = FString(TEXT("Cross Cutler. Find the address."));
			Beat.Trigger = FName(TEXT("TRG_B05_Address"));
			Beat.Mechanic = FString(TEXT("walk"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Rivers: \"This is it. On my mark.\""));
			Beat.ScriptRef = FString(TEXT("p.10-11 'This is it. On my mark.'"));
			Beat.CheckpointLocation = FVector(950.0, 640.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B05a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Shoe Shop"));
			Beat.Objective = FString(TEXT("Read the sign. This is his shop, too."));
			Beat.Trigger = FName(TEXT("TRG_B05a_Shop"));
			Beat.Mechanic = FString(TEXT("walk; the hand-painted sign"));
			Beat.OnStart = FString(TEXT("CORTAZ SHOE REPAIR \u2014 CLOSED. The sign is hand-painted, the paint peeling."));
			Beat.OnDone = FString(TEXT("He fixes shoes down here. He kills people upstairs."));
			Beat.ScriptRef = FString(TEXT("p.10-11 the closed shop below the apartment (expanded)"));
			Beat.CheckpointLocation = FVector(1800.0, -630.0, 15.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B06"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Lock"));
			Beat.Objective = FString(TEXT("Pick the lock. Tyler and John screen you."));
			Beat.Trigger = FName(TEXT("TRG_B06_Lockpick"));
			Beat.Mechanic = FString(TEXT("hold (3 s) at the door -> the door opens"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Click."));
			Beat.ScriptRef = FString(TEXT("p.11 'picks the lock while Tyler and John stand around him'"));
			Beat.CheckpointLocation = FVector(1560.0, -630.0, 15.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B07"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Split Up"));
			Beat.Objective = FString(TEXT("Split up. Find him."));
			Beat.Trigger = FName(TEXT("TRG_B07_Landing"));
			Beat.Mechanic = FString(TEXT("stealth: climb the stairs"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Rivers (whispering): \"Split up and find him.\""));
			Beat.ScriptRef = FString(TEXT("p.11 'Split up and find him' (whispering)"));
			Beat.CheckpointLocation = FVector(2010.0, -880.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B07a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Stairwell"));
			Beat.Objective = FString(TEXT("Climb the stairs slowly. Every step creaks."));
			Beat.Trigger = FName(TEXT("TRG_B07a_Stairs"));
			Beat.Mechanic = FString(TEXT("hold (2 s) on the stair; slow climb, no running"));
			Beat.OnStart = FString(TEXT("The stairs are narrow and every tread is loose."));
			Beat.OnDone = FString(TEXT("Up. Quiet. The living room is ahead."));
			Beat.ScriptRef = FString(TEXT("p.11 the climb to L1 (expanded)"));
			Beat.CheckpointLocation = FVector(2010.0, -880.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B08"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Downstairs"));
			Beat.Objective = FString(TEXT("Search the apartment. Stay quiet."));
			Beat.Trigger = FName(TEXT("TRG_B08_Stair2"));
			Beat.Mechanic = FString(TEXT("stealth: noise (glass on the floor), hiding spots (pantry, behind the couch)"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT(""));
			Beat.ScriptRef = FString(TEXT("p.11 (apartment, 11:02 AM)"));
			Beat.CheckpointLocation = FVector(2150.0, -1425.0, 380.0);
			Beat.CheckpointYaw = 180.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B08a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Photograph"));
			Beat.Objective = FString(TEXT("Search the living room. Link what Cortaz kept to what it proves."));
			Beat.Trigger = FName(TEXT("TRG_B08a_Photo"));
			Beat.Mechanic = FString(TEXT("deduction: link 3 kept objects to what they prove (3 links, any order)"));
			Beat.OnStart = FString(TEXT("Cortaz kept things. A photo. A key ring. A roll of cash."));
			Beat.OnDone = FString(TEXT("He knew the bodega owner. He had the back-door key. He kept the till money. This was planned."));
			Beat.ScriptRef = FString(TEXT("p.11 the living room, searched (expanded)"));
			Beat.CheckpointLocation = FVector(1700.0, -1150.0, 380.0);
			Beat.CheckpointYaw = 180.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B09"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Upstairs"));
			Beat.Objective = FString(TEXT("Follow the TV."));
			Beat.Trigger = FName(TEXT("TRG_B09_BedroomDoor"));
			Beat.Mechanic = FString(TEXT("stealth: creaky floorboard; staged: Tyler slips in, one suppressed shot, CLEAR"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Tyler slips past you into the bedroom. One suppressed shot. Tyler: \"CLEAR.\""));
			Beat.ScriptRef = FString(TEXT("p.11 'toward the sound of the killer watching TV in bed'"));
			Beat.CheckpointLocation = FVector(1240.0, -1405.0, 380.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B10"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Gas and a Candle"));
			Beat.Objective = FString(TEXT("Regroup downstairs."));
			Beat.Trigger = FName(TEXT("TRG_B10_Kitchen"));
			Beat.Mechanic = FString(TEXT("staged: John opens the gas, strikes a match, lights the candle"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("John opens the gas on the stove. Strikes a match. Lights a candle."));
			Beat.ScriptRef = FString(TEXT("p.11 'JOHN turns on gas and lights a candle'"));
			Beat.CheckpointLocation = FVector(1800.0, -1405.0, 710.0);
			Beat.CheckpointYaw = 180.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B11"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("Get out-"));
			Beat.Trigger = FName(TEXT("TRG_SHIFT_SnapBack"));
			Beat.Mechanic = FString(TEXT("SHIFT: LS_Trial1_Shift swaps State A (lived-in) for State B (burning), the building explodes"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The building burns. Walk to the Lucky Star."));
			Beat.ScriptRef = FString(TEXT("p.11 'headaches... noses bleed... violently teleported'"));
			Beat.CheckpointLocation = FVector(1960.0, -1080.0, 380.0);
			Beat.CheckpointYaw = 90.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B12"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("Walk to the Lucky Star. See what changed."));
			Beat.Trigger = FName(TEXT("TRG_B12_Aftermath"));
			Beat.Mechanic = FString(TEXT("walk: Timeline Sight flickers on at the bodega (the owner is alive in S1)"));
			Beat.OnStart = FString(TEXT("The smoke is still rising behind you."));
			Beat.OnDone = FString(TEXT("Walk to the Lucky Star. See what changed."));
			Beat.ScriptRef = FString(TEXT("p.11 end: the snap-back, then S1 \u2014 the bodega lives"));
			Beat.CheckpointLocation = FVector(1900.0, 560.0, 15.0);
			Beat.CheckpointYaw = -95.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("B12a"));
			Beat.TrialId = FName(TEXT("T1"));
			Beat.ChapterId = FName(TEXT("6"));
			Beat.Name = FString(TEXT("The Ledger, Changed"));
			Beat.Objective = FString(TEXT("Read the Ledger on the news stand. It says something different now."));
			Beat.Trigger = FName(TEXT("TRG_B12a_Ledger"));
			Beat.Mechanic = FString(TEXT("walk: Timeline Sight flickers \u2014 the front page has changed (the handoff to chapter 7)"));
			Beat.OnStart = FString(TEXT("The news stand. The Ledger is still warm from the press."));
			Beat.OnDone = FString(TEXT("TRIAL 1 - COMPLETE. Lakemont, January 22, 2008. History edited. The bodega lives."));
			Beat.ScriptRef = FString(TEXT("p.11 end (expanded): the paper says otherwise now"));
			Beat.CheckpointLocation = FVector(1100.0, 850.0, 15.0);
			Beat.CheckpointYaw = -90.0f;
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T2"));
		Trial.ChapterId = FName(TEXT("6b"));
		Trial.Name = FString(TEXT("The Fire of '78"));
		Trial.Map = FName(TEXT("L_Trial2_Riverside1978"));
		Trial.EntryState = ETimelineState::S1;
		Trial.PlayAs = FString(TEXT("Rivers (+Tyler, John)"));
		Trial.ReturnChapter = FName(TEXT("6c"));
		Trial.ReturnMap = FName(TEXT("L_Trial3_Midtown1990s"));
		Trial.ReturnState = ETimelineState::S1a;
		Trial.OpenFlag = FName(TEXT("trials_2_3_open"));
		Trial.CompleteFlag = FName(TEXT("trial2_complete"));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T2B.11"));
		Trial.ShiftFrom = ETimelineState::S1;
		Trial.ShiftTo = ETimelineState::S1a;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The fire: the hall in smoke, two things to save and time for one \u2014 the child or the building."));
		Trial.Difficulty.Skill = FString(TEXT("Triage under pressure \u2014 choose, then commit; the smoke does not wait."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T2B.10d"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("B12"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T2B.10d and you restart T2B.10d \u2014 the second man raises the alarm and the rooftops reset. Quit without a quick-save and you resume at the Trial 1 aftermath autosave B12."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.1"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Arrival, 1978"));
			Beat.Objective = FString(TEXT("1978 Riverside. Hide the suits."));
			Beat.Trigger = FName(TEXT("TRG_T2_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) at the dumpster \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("1978. Riverside, Lakemont. The tenement is still standing \u2014 for now."));
			Beat.OnDone = FString(TEXT("Suits hidden. Caps on. Three men who do not belong in 1978."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.2"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Tenement"));
			Beat.Objective = FString(TEXT("Walk to the tenement. Thirty people live here."));
			Beat.Trigger = FName(TEXT("TRG_T2_Tenement"));
			Beat.Mechanic = FString(TEXT("walk: the block, before the fire"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("The tenement. Laundry lines, kids on the stoop. Thirty people."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.3"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Rooftop Chase"));
			Beat.Objective = FString(TEXT("Chase the arsonist across the rooftops."));
			Beat.Trigger = FName(TEXT("TRG_T2_Roof1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 rooftops \u2014 the arsonist is ahead of you"));
			Beat.OnStart = FString(TEXT("There \u2014 on the roofs. He has the can."));
			Beat.OnDone = FString(TEXT("You are gaining. He is not getting away."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T2_Roof1")));
			Beat.ChecklistLabels.Add(FString(TEXT("rooftop 1: the tenement roof")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T2_Roof2")));
			Beat.ChecklistLabels.Add(FString(TEXT("rooftop 2: the laundry roof")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T2_Roof3")));
			Beat.ChecklistLabels.Add(FString(TEXT("rooftop 3: the corner roof")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.3a"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Tenant on the Roof"));
			Beat.Objective = FString(TEXT("A tenant on the roof saw him. Ask about the man, or warn her to leave."));
			Beat.Trigger = FName(TEXT("TRG_T2_Tenant"));
			Beat.Mechanic = FString(TEXT("dialogue: the tenant saw the arsonist \u2014 ask, or warn"));
			Beat.OnStart = FString(TEXT("A tenant, on the roof, watching the man with the can. She saw his face."));
			Beat.OnDone = FString(TEXT("Choice recorded. The tenant believes you \u2014 or she believes the fear in your voice."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.4"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Arsonist"));
			Beat.Objective = FString(TEXT("Do not be seen. Watch where he goes."));
			Beat.Trigger = FName(TEXT("TRG_T2_Watch"));
			Beat.Mechanic = FString(TEXT("stealth: the arsonist checks the alley \u2014 stay out of sight"));
			Beat.OnStart = FString(TEXT("He stops. He looks back. Do not move."));
			Beat.OnDone = FString(TEXT("He goes in the back door. The can is inside."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.5"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Clues"));
			Beat.Objective = FString(TEXT("Work out who set the fire. Link the clues."));
			Beat.Trigger = FName(TEXT("TRG_T2_Clues"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 clues to the arsonist (D.link)"));
			Beat.OnStart = FString(TEXT("Gas can. A note. A matchbook. Three clues, one man."));
			Beat.OnDone = FString(TEXT("It is him. The landlord's man. He was paid to burn it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.5a"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Matchbook"));
			Beat.Objective = FString(TEXT("Three matchbooks in his coat. Pick the one that proves who paid him."));
			Beat.Trigger = FName(TEXT("TRG_T2_Matchbook"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the matchbook from the landlord's bar (D.pick)"));
			Beat.OnStart = FString(TEXT("Three matchbooks in his coat. One of them is from the landlord's bar."));
			Beat.OnDone = FString(TEXT("The Golden Lantern. The landlord drinks there. He was paid there."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.6"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Stop the Ignition"));
			Beat.Objective = FString(TEXT("Stop him lighting it. Choose: save the child first, or the building?"));
			Beat.Trigger = FName(TEXT("TRG_T2_Choose"));
			Beat.Mechanic = FString(TEXT("dialogue: the child in the back room, or the can in the hall"));
			Beat.OnStart = FString(TEXT("A child, asleep in the back room. The can, in the hall."));
			Beat.OnDone = FString(TEXT("Choice recorded. What you save is what the ripple remembers."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.6a"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Hall, in Smoke"));
			Beat.Objective = FString(TEXT("Move through the hall in the smoke. He is still inside, with a second can."));
			Beat.Trigger = FName(TEXT("TRG_T2_Hall"));
			Beat.Mechanic = FString(TEXT("stealth: the hall, in smoke \u2014 the arsonist is still inside"));
			Beat.OnStart = FString(TEXT("Smoke in the hall. He is still in there, with a second can."));
			Beat.OnDone = FString(TEXT("Past him. He never saw you. The second can is in your hand now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.6b"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Second Can"));
			Beat.Objective = FString(TEXT("A second can, under the stairs. Take it quietly \u2014 he is still in the hall."));
			Beat.Trigger = FName(TEXT("TRG_T2_Can2"));
			Beat.Mechanic = FString(TEXT("stealth: the hall, in smoke \u2014 the second can is under the stairs"));
			Beat.OnStart = FString(TEXT("Under the stairs. A second can. He did not bring one."));
			Beat.OnDone = FString(TEXT("The second can is in your hand now. The hall is yours to cross."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 250.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.7"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Partial Fire"));
			Beat.Objective = FString(TEXT("The fire starts anyway. Get everyone out."));
			Beat.Trigger = FName(TEXT("TRG_T2_Fire"));
			Beat.Mechanic = FString(TEXT("hold (3 s): pull the alarm \u2014 the tenement empties"));
			Beat.OnStart = FString(TEXT("Smoke. The alarm. People are running."));
			Beat.OnDone = FString(TEXT("They are out. All of them \u2014 except the child, upstairs."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.8"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Carry the Child"));
			Beat.Objective = FString(TEXT("Carry the child out through the smoke."));
			Beat.Trigger = FName(TEXT("TRG_T2_Carry1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 stairwell waypoints, carrying the child"));
			Beat.OnStart = FString(TEXT("Up the stairs. The smoke is thick. The child is coughing."));
			Beat.OnDone = FString(TEXT("Out. The child is alive. The building is not."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T2_Carry1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the stairs, carrying the child")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T2_Carry2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the landing, carrying the child")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.9"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Collapse"));
			Beat.Objective = FString(TEXT("Run. The tenement is coming down."));
			Beat.Trigger = FName(TEXT("TRG_T2_Collapse"));
			Beat.Mechanic = FString(TEXT("objective: run clear as the roof goes"));
			Beat.OnStart = FString(TEXT("The roof goes. Run."));
			Beat.OnDone = FString(TEXT("You are clear. Behind you, the tenement folds."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.10"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Arsonist, Again"));
			Beat.Objective = FString(TEXT("He is still here. End it \u2014 or let him run."));
			Beat.Trigger = FName(TEXT("TRG_T2_End"));
			Beat.Mechanic = FString(TEXT("combat: one wave, 1 enemy \u2014 the arsonist, armed"));
			Beat.OnStart = FString(TEXT("He has a knife. He is not running."));
			Beat.OnDone = FString(TEXT("He is down. Tyler ties him up. The police will find him in the morning \u2014 in 1978."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.10a"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Arsonist's Plea"));
			Beat.Objective = FString(TEXT("He is tied up, and begging. What do you tell the 1978 police?"));
			Beat.Trigger = FName(TEXT("TRG_T2_Plea"));
			Beat.Mechanic = FString(TEXT("dialogue: the tied-up arsonist begs \u2014 tell the police, or say nothing"));
			Beat.OnStart = FString(TEXT("He is tied up, and begging. 'It was the landlord. He paid me.'"));
			Beat.OnDone = FString(TEXT("Tyler ties the knot tighter. The police will find him in the morning \u2014 in 1978."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.10b"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Landlord's Man"));
			Beat.Objective = FString(TEXT("He is tied up, and he knows who paid him. Press him for the name, or let him go quiet."));
			Beat.Trigger = FName(TEXT("TRG_T2_Name"));
			Beat.Mechanic = FString(TEXT("dialogue: the tied-up arsonist knows the landlord's name \u2014 press him, or let him go quiet"));
			Beat.OnStart = FString(TEXT("He is tied up. 'I will tell you his name. But then he will know I talked.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. A name, or silence. Either way, the landlord will hire another man."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.10c"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Second Man"));
			Beat.Objective = FString(TEXT("The arsonist says the landlord sent a second man to watch the roof. Pick which roof he is on."));
			Beat.Trigger = FName(TEXT("TRG_T2_SecondMan"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the roof the second man is watching from (D.pick)"));
			Beat.OnStart = FString(TEXT("Three roofs, one sightline. The second man is watching the alley \u2014 find his roof before he sees Tyler."));
			Beat.OnDone = FString(TEXT("The roof is right. The second man is up there, watching the alley \u2014 and he has not seen Tyler yet."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.10d"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Roof Run"));
			Beat.Objective = FString(TEXT("Cross the rooftops to the second man without being seen."));
			Beat.Trigger = FName(TEXT("TRG_T2_RoofRun"));
			Beat.Mechanic = FString(TEXT("stealth: the rooftops \u2014 the second man is watching; seen twice and he raises the alarm (fail: restart the beat)"));
			Beat.OnStart = FString(TEXT("The rooftops, in the dark. The second man is watching the alley below."));
			Beat.OnDone = FString(TEXT("Past him. He is watching the alley, and you are already behind him."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.11"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S1 -> S1a, live."));
			Beat.Trigger = FName(TEXT("TRG_T2_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. The block rewrites itself while you watch."));
			Beat.OnDone = FString(TEXT("S1a Saved Block. The tenement never burned."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("Walk the saved block. See what changed."));
			Beat.Trigger = FName(TEXT("TRG_T2_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: the rebuilt block \u2014 new families, a park that is houses"));
			Beat.OnStart = FString(TEXT("The block is alive. A boy who would have died is a teenager on the corner."));
			Beat.OnDone = FString(TEXT("TRIAL 2 - COMPLETE. The cost: a community centre built for the fire victims never existed."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12a"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Boy on the Corner"));
			Beat.Objective = FString(TEXT("The teenager on the corner. In one version of this block, he died in the fire."));
			Beat.Trigger = FName(TEXT("TRG_T2_Boy"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the boy, in both versions of the block"));
			Beat.OnStart = FString(TEXT("The teenager on the corner. In one version of this block, he died in the fire."));
			Beat.OnDone = FString(TEXT("He is alive in this one. The block remembers what you chose \u2014 the child, the building, the tenant who warned the others."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("saved_child_1978")));
			Beat.ReadsFlags.Add(FName(TEXT("saved_building_1978")));
			Beat.ReadsFlags.Add(FName(TEXT("tenant_warned")));
			Beat.ReadsFlags.Add(FName(TEXT("tenant_named_landlord")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12b"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Centre That Never Was"));
			Beat.Objective = FString(TEXT("Look at the saved block through Timeline Sight. A centre that would have been built for the fire victims never existed."));
			Beat.Trigger = FName(TEXT("TRG_T2_Centre"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the community centre that was never built"));
			Beat.OnStart = FString(TEXT("The block, through the Sight. No community centre. It was only ever built for the fire victims."));
			Beat.OnDone = FString(TEXT("No centre. The block is alive, and the price is written in what is not here. The landlord's name is in your pocket now \u2014 or it is not."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t2_pressed_name")));
			Beat.ReadsFlags.Add(FName(TEXT("t2_let_quiet")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12c"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Tenant's Window"));
			Beat.Objective = FString(TEXT("The tenant from the roof is at her window. Tell her what happened to the landlord's man, or keep it to yourself."));
			Beat.Trigger = FName(TEXT("TRG_T2_Window"));
			Beat.Mechanic = FString(TEXT("dialogue: the tenant, at her window \u2014 tell her, or keep it to yourself"));
			Beat.OnStart = FString(TEXT("The tenant, at her window. She has been waiting to hear what happened to the landlord's man."));
			Beat.OnDone = FString(TEXT("Choice recorded. The block remembers what you told her \u2014 or what you kept from her."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12d"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Block, in Both Versions"));
			Beat.Objective = FString(TEXT("Look at the saved block through Timeline Sight, one last time. The block, in both versions."));
			Beat.Trigger = FName(TEXT("TRG_T2_BothVersions"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the block, in both versions"));
			Beat.OnStart = FString(TEXT("The block, through the Sight. The fire, and no fire. The centre, and no centre."));
			Beat.OnDone = FString(TEXT("Both versions, at once. The tenant knows, or she does not \u2014 and the block is alive either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t2b_told_tenant")));
			Beat.ReadsFlags.Add(FName(TEXT("t2b_kept_quiet")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12e"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Boy's Mother"));
			Beat.Objective = FString(TEXT("The teenager's mother is on the corner. Tell her who pulled her son out of the fire, or keep it to yourself."));
			Beat.Trigger = FName(TEXT("TRG_T2_Mother"));
			Beat.Mechanic = FString(TEXT("dialogue: the boy's mother \u2014 tell her, or keep it to yourself"));
			Beat.OnStart = FString(TEXT("The teenager's mother, on the corner. She wants to know who pulled her son out of the fire."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows a stranger's name, or she never will, and the block is alive either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12f"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Block's New Name"));
			Beat.Objective = FString(TEXT("The rebuilt block gets a cornerstone, and the city wants a name on it. Pick the name the block should carry."));
			Beat.Trigger = FName(TEXT("TRG_T2_BlockName"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the name the rebuilt block should carry (D.pick)"));
			Beat.OnStart = FString(TEXT("A cornerstone, for the rebuilt block. Three names, one stone."));
			Beat.OnDone = FString(TEXT("The name is right. The block remembers the tenant who warned it, not the landlord who paid to burn it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t2c_told_mother")));
			Beat.ReadsFlags.Add(FName(TEXT("t2c_kept_quiet")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12g"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Cornerstone, Read Aloud"));
			Beat.Objective = FString(TEXT("The mother reads the cornerstone aloud, and asks who the tenant was."));
			Beat.Trigger = FName(TEXT("TRG_T2_Cornerstone"));
			Beat.Mechanic = FString(TEXT("dialogue: the cornerstone \u2014 tell her, or let the stone speak"));
			Beat.OnStart = FString(TEXT("The mother, at the cornerstone, reading the name aloud. She wants to know who the tenant was."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the tenant warned the block, or the stone says it for her."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12h"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Block, Years Later"));
			Beat.Objective = FString(TEXT("The Sight holds the block, years on. Pick the line the memorial should carry."));
			Beat.Trigger = FName(TEXT("TRG_T2_Memorial"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the line the memorial should carry (D.pick)"));
			Beat.OnStart = FString(TEXT("A memorial, for the block, years later. Three lines, one stone."));
			Beat.OnDone = FString(TEXT("The line is right. The block remembers the tenant who warned it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t2d_told_mother2")));
			Beat.ReadsFlags.Add(FName(TEXT("t2d_let_stone")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12i"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Tenant's Granddaughter"));
			Beat.Objective = FString(TEXT("The tenant's granddaughter asks who warned the block that night."));
			Beat.Trigger = FName(TEXT("TRG_T2_Granddaughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the tenant's granddaughter \u2014 tell her, or let the family tell it"));
			Beat.OnStart = FString(TEXT("The tenant's granddaughter, on the corner. She wants to know who warned the block."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows her grandmother warned the block, or the family tells it their way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T2B.12j"));
			Beat.TrialId = FName(TEXT("T2"));
			Beat.ChapterId = FName(TEXT("6b"));
			Beat.Name = FString(TEXT("The Block, in the Present"));
			Beat.Objective = FString(TEXT("Look at the block in the present, through Timeline Sight. The granddaughter's family still lives there."));
			Beat.Trigger = FName(TEXT("TRG_T2_BlockPresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the block, in the present"));
			Beat.OnStart = FString(TEXT("The block, in the present. The tenant's line, on the stone, and her granddaughter's family inside."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or the family tells it, and the block is alive either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t2e_told_granddaughter")));
			Beat.ReadsFlags.Add(FName(TEXT("t2e_let_family")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T3"));
		Trial.ChapterId = FName(TEXT("6c"));
		Trial.Name = FString(TEXT("The Councilman"));
		Trial.Map = FName(TEXT("L_Trial3_Midtown1990s"));
		Trial.EntryState = ETimelineState::S1a;
		Trial.PlayAs = FString(TEXT("Rivers"));
		Trial.ReturnChapter = FName(TEXT("7"));
		Trial.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		Trial.ReturnState = ETimelineState::S1b;
		Trial.OpenFlag = NAME_None;
		Trial.CompleteFlag = FName(TEXT("trial3_complete"));
		Trial.ExtraCompleteFlags.Add(FName(TEXT("trials_2_3_complete")));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T3B.10"));
		Trial.ShiftFrom = ETimelineState::S1a;
		Trial.ShiftTo = ETimelineState::S1b;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("Blending in at the fundraiser: one wrong answer and the donor notices the stranger in the suit."));
		Trial.Difficulty.Skill = FString(TEXT("Social stealth \u2014 read the room, answer like a donor."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T3B.10a"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("T2B.12"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T3B.10a and you restart T3B.10a \u2014 the grey coat keeps you in sight and the crowd resets. Quit without a quick-save and you resume at the Trial 2 snap-back autosave T2B.12."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.1"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Arrival, 1990s"));
			Beat.Objective = FString(TEXT("1990s Midtown. Hide the suits."));
			Beat.Trigger = FName(TEXT("TRG_T3_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("1990s Midtown. The fundraiser is tonight, in the hall across the plaza."));
			Beat.OnDone = FString(TEXT("Suits hidden. You are a donor now. Act like one."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.2"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Fundraiser"));
			Beat.Objective = FString(TEXT("Blend in at the fundraiser. A dark mirror of the gala."));
			Beat.Trigger = FName(TEXT("TRG_T3_Hall"));
			Beat.Mechanic = FString(TEXT("stealth: the fundraiser \u2014 do not stand out, do not be seen twice"));
			Beat.OnStart = FString(TEXT("Champagne. Speeches. The same room as the gala, ten years earlier, smaller."));
			Beat.OnDone = FString(TEXT("You are in. Nobody has looked at you twice."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.2a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Waiter"));
			Beat.Objective = FString(TEXT("A waiter mistakes you for a donor from the old days. Pump him, or deflect."));
			Beat.Trigger = FName(TEXT("TRG_T3_Waiter"));
			Beat.Mechanic = FString(TEXT("dialogue: the waiter knows the councilman's night \u2014 ask, or deflect"));
			Beat.OnStart = FString(TEXT("A waiter, with champagne. He thinks he knows you. He knows the councilman better."));
			Beat.OnDone = FString(TEXT("Choice recorded. The councilman's night is either on a schedule, or on your patience."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.3"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Donors"));
			Beat.Objective = FString(TEXT("Listen. Find out who the councilman is here with."));
			Beat.Trigger = FName(TEXT("TRG_T3_Listen"));
			Beat.Mechanic = FString(TEXT("dialogue: a donor, talking too much after two drinks"));
			Beat.OnStart = FString(TEXT("A donor, talking. The councilman blocked Rivers' funding. He brags about it."));
			Beat.OnDone = FString(TEXT("He blocked it for a kickback. He will do it again next year."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.4"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The File"));
			Beat.Objective = FString(TEXT("Pick the right file. One man is the target."));
			Beat.Trigger = FName(TEXT("TRG_T3_File"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the councilman from 3 files (D.pick)"));
			Beat.OnStart = FString(TEXT("Three files on the table. One of them is the man who blocked you."));
			Beat.OnDone = FString(TEXT("Councilman Hale. Corrupt, and proud of it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.4a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Ledger's Second Page"));
			Beat.Objective = FString(TEXT("The ledger's second page. Link the donor, the amount and the date to what they prove."));
			Beat.Trigger = FName(TEXT("TRG_T3_Ledger"));
			Beat.Mechanic = FString(TEXT("puzzle: link 3 ledger entries to what they prove (D.link)"));
			Beat.OnStart = FString(TEXT("Three entries, one kickback. The donor, the amount, the date."));
			Beat.OnDone = FString(TEXT("The kickback, the blocked funding, the vote. Three entries, one man."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.5a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Service Corridor"));
			Beat.Objective = FString(TEXT("Wait in the service corridor. Eleven sharp, if the waiter was right."));
			Beat.Trigger = FName(TEXT("TRG_T3_Corridor"));
			Beat.Mechanic = FString(TEXT("stealth: the service corridor \u2014 wait for eleven, do not be seen"));
			Beat.OnStart = FString(TEXT("The corridor. Eleven sharp, if the waiter was right. If he was not, you wait anyway."));
			Beat.OnDone = FString(TEXT("Eleven. Footsteps. He is coming down the corridor, alone."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("waiter_schedule")));
			Beat.ReadsFlags.Add(FName(TEXT("waiter_deflected")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.5"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Kill"));
			Beat.Objective = FString(TEXT("Follow him to the service corridor. End it, quietly."));
			Beat.Trigger = FName(TEXT("TRG_T3_Kill"));
			Beat.Mechanic = FString(TEXT("hold (3 s): the corridor \u2014 staged, quiet, fixed outcome"));
			Beat.OnStart = FString(TEXT("The corridor. No cameras. No witnesses."));
			Beat.OnDone = FString(TEXT("It is done. Quiet. The fundraiser goes on, downstairs."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.5b"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Coat Check"));
			Beat.Objective = FString(TEXT("His coat, on the hook. What was he carrying tonight?"));
			Beat.Trigger = FName(TEXT("TRG_T3_Coat"));
			Beat.Mechanic = FString(TEXT("objective: the coat check \u2014 the councilman's coat, and what is inside it"));
			Beat.OnStart = FString(TEXT("His coat. Heavy, in the pocket. An envelope."));
			Beat.OnDone = FString(TEXT("The envelope: a donor list, and your name crossed out in his hand. He knew who you were."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.6"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Getaway Car"));
			Beat.Objective = FString(TEXT("Get to the car. The night is not over."));
			Beat.Trigger = FName(TEXT("TRG_T3_Car"));
			Beat.Mechanic = FString(TEXT("vehicle: the getaway car \u2014 drive it, or walk if no car asset exists"));
			Beat.OnStart = FString(TEXT("The car is across the plaza. Keys in your pocket."));
			Beat.OnDone = FString(TEXT("In the car. Engine on."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-2000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.7"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Assistant Doubts"));
			Beat.Objective = FString(TEXT("The assistant asks what you just did. Answer her."));
			Beat.Trigger = FName(TEXT("TRG_T3_Doubt"));
			Beat.Mechanic = FString(TEXT("dialogue: TIMED 10 s \u2014 she asks if this is still about Isabella"));
			Beat.OnStart = FString(TEXT("The assistant: 'Is this still about Isabella? Or is it about you now?'"));
			Beat.OnDone = FString(TEXT("You answer. She does not look convinced. (Design doc: ch. 5's cage scene could move after 6c \u2014 Hunter's call.)"));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.7a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Assistant's Silence"));
			Beat.Objective = FString(TEXT("In the car, the assistant goes quiet. Apologise, or double down."));
			Beat.Trigger = FName(TEXT("TRG_T3_Silence"));
			Beat.Mechanic = FString(TEXT("dialogue: the assistant's silence \u2014 apologise, or double down"));
			Beat.OnStart = FString(TEXT("In the car, the assistant goes quiet. The fundraiser is behind you. The question is not."));
			Beat.OnDone = FString(TEXT("She does not look convinced. The car drives on."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.7b"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Where the Money Goes"));
			Beat.Objective = FString(TEXT("The assistant asks where the councilman's money goes now. The research, or the city?"));
			Beat.Trigger = FName(TEXT("TRG_T3_Money"));
			Beat.Mechanic = FString(TEXT("dialogue: the assistant asks where the money goes \u2014 the research, or the city"));
			Beat.OnStart = FString(TEXT("The assistant: 'His money. Where does it go now? The research, or the city?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. The money has a destination now. So does the guilt."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.8"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Car Chase"));
			Beat.Objective = FString(TEXT("Lose the tail through period Midtown."));
			Beat.Trigger = FName(TEXT("TRG_T3_Chase1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 turns \u2014 lose the tail, do not crash"));
			Beat.OnStart = FString(TEXT("A tail. Two cars back. Lose them."));
			Beat.OnDone = FString(TEXT("Gone. The tail is three blocks behind you, guessing."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Chase1")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 1: the plaza")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Chase2")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 2: the avenue")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Chase3")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 3: the garage")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.9"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Lose the Tail"));
			Beat.Objective = FString(TEXT("Park the car. Walk away like a donor."));
			Beat.Trigger = FName(TEXT("TRG_T3_Park"));
			Beat.Mechanic = FString(TEXT("stealth: the garage \u2014 do not be seen leaving the car"));
			Beat.OnStart = FString(TEXT("The garage. Park it. Walk out like you own the place."));
			Beat.OnDone = FString(TEXT("Out. The car is someone else's problem now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.9a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Garage Attendant"));
			Beat.Objective = FString(TEXT("The garage attendant saw the car. Talk him past it."));
			Beat.Trigger = FName(TEXT("TRG_T3_Attendant"));
			Beat.Mechanic = FString(TEXT("dialogue: the attendant saw the car \u2014 a donor, or a lost man"));
			Beat.OnStart = FString(TEXT("The attendant: 'Nice car, sir.' He saw the plates. He saw you, too."));
			Beat.OnDone = FString(TEXT("Out. The car is someone else's problem now \u2014 and so is the attendant's memory of it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.10a"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Second Tail"));
			Beat.Objective = FString(TEXT("A man in a grey coat picks you up on foot, out of the garage. Lose him in the crowd."));
			Beat.Trigger = FName(TEXT("TRG_T3_Tail1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 turns \u2014 lose the second tail, do not be seen standing still (fail: he keeps you in sight to the third turn, restart the beat)"));
			Beat.OnStart = FString(TEXT("A grey coat, two people back. He is not shopping."));
			Beat.OnDone = FString(TEXT("Gone. He is three turns behind you, guessing at a crowd."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Tail1")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 1: the fountain")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Tail2")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 2: the newsstand")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T3_Tail3")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 3: the subway stairs")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.10"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S1a -> S1b, live."));
			Beat.Trigger = FName(TEXT("TRG_T3_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. Midtown rewrites itself while you watch."));
			Beat.OnDone = FString(TEXT("S1b Rivers' City. Your name is on everything now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.11"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("Walk Rivers Plaza. See what changed."));
			Beat.Trigger = FName(TEXT("TRG_T3_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: Echo cars on every street, cameras on every corner"));
			Beat.OnStart = FString(TEXT("Rivers Plaza. Billboards, towers, cameras. Utopian on the surface."));
			Beat.OnDone = FString(TEXT("TRIAL 3 - COMPLETE. Quietly controlled underneath."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Cost"));
			Beat.Objective = FString(TEXT("You erased a man for funding. Say it out loud."));
			Beat.Trigger = FName(TEXT("TRG_T3_Cost"));
			Beat.Mechanic = FString(TEXT("dialogue: Rivers, alone, rationalising \u2014 the descent, in his own words"));
			Beat.OnStart = FString(TEXT("It was for the research. It was for Isabella. It was for the city."));
			Beat.OnDone = FString(TEXT("You almost believe it. That is the problem."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12b"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaza, Renamed"));
			Beat.Objective = FString(TEXT("Rivers Plaza. A plaque with your name on it. Read what the money bought."));
			Beat.Trigger = FName(TEXT("TRG_T3_Plaque"));
			Beat.Mechanic = FString(TEXT("objective: the plaza, renamed \u2014 a plaque with your name on it"));
			Beat.OnStart = FString(TEXT("The plaque. Rivers Plaza. Your name, in brass."));
			Beat.OnDone = FString(TEXT("The plaza remembers what you chose to fund \u2014 the research, or the city that carries your name."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t3_fund_research")));
			Beat.ReadsFlags.Add(FName(TEXT("t3_keep_city")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12c"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Donor's Toast"));
			Beat.Objective = FString(TEXT("A donor raises a glass to Rivers Plaza. Drink with him, or walk away from the toast."));
			Beat.Trigger = FName(TEXT("TRG_T3_Toast"));
			Beat.Mechanic = FString(TEXT("dialogue: the donor's toast \u2014 raise a glass, or walk away"));
			Beat.OnStart = FString(TEXT("A donor, with champagne. 'To Rivers Plaza. To the man who made it.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. The toast goes on with you, or without you \u2014 and the plaza keeps your name either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12d"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaque's Second Name"));
			Beat.Objective = FString(TEXT("The plaque has a second name on it, smaller. Pick the name that belongs there."));
			Beat.Trigger = FName(TEXT("TRG_T3_Plaque2"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the name the plaque should carry (D.pick)"));
			Beat.OnStart = FString(TEXT("Two names, one plaque. One of them belongs here. The other one was erased."));
			Beat.OnDone = FString(TEXT("The name is right. The plaza remembers the man who paid for it \u2014 and the man who was erased for it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12e"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Donor's Daughter"));
			Beat.Objective = FString(TEXT("A young donor asks what Rivers Plaza cost, and who paid it. Tell her, or deflect."));
			Beat.Trigger = FName(TEXT("TRG_T3_Daughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the donor's daughter \u2014 tell her, or deflect"));
			Beat.OnStart = FString(TEXT("A young donor, with her father's champagne. 'What did the plaza cost? Who paid for it?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows what the plaza cost, or she keeps drinking to it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12f"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaza, at Night"));
			Beat.Objective = FString(TEXT("Look at the plaza at night, through Timeline Sight. The brass, the cameras, the name."));
			Beat.Trigger = FName(TEXT("TRG_T3_PlazaNight"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the plaza, at night"));
			Beat.OnStart = FString(TEXT("The plaza, at night. The brass, the cameras, the name."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not, and the plaza keeps your name either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t3c_told_daughter")));
			Beat.ReadsFlags.Add(FName(TEXT("t3c_deflected")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12g"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Donor's Son"));
			Beat.Objective = FString(TEXT("The donor's son asks if the plaza was bought with a life."));
			Beat.Trigger = FName(TEXT("TRG_T3_Son"));
			Beat.Mechanic = FString(TEXT("dialogue: the donor's son \u2014 tell him, or deflect"));
			Beat.OnStart = FString(TEXT("The donor's son, with his father's champagne. 'Did someone die for this plaza, or did my father just pay for it?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows what the plaza cost, or he keeps drinking to it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12h"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaza, in the Present"));
			Beat.Objective = FString(TEXT("Look at the plaza in the present, through Timeline Sight. The name on the plaque has not changed."));
			Beat.Trigger = FName(TEXT("TRG_T3_PlazaPresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the plaza, in the present"));
			Beat.OnStart = FString(TEXT("The plaza, in the present. The brass, the cameras, the name."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and the plaza keeps your name either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t3d_told_son")));
			Beat.ReadsFlags.Add(FName(TEXT("t3d_deflected")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12i"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaza's Name"));
			Beat.Objective = FString(TEXT("The donor's son is back, and asks if the plaza's name should change."));
			Beat.Trigger = FName(TEXT("TRG_T3_PlazaName"));
			Beat.Mechanic = FString(TEXT("dialogue: the plaza's name \u2014 it stays, or the city renames it"));
			Beat.OnStart = FString(TEXT("The donor's son, at the plaque. The city wants to rename the plaza, and he wants to know if the name stays."));
			Beat.OnDone = FString(TEXT("Choice recorded. The name stays, or the city renames it, and the plaque keeps the receipt either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T3B.12j"));
			Beat.TrialId = FName(TEXT("T3"));
			Beat.ChapterId = FName(TEXT("6c"));
			Beat.Name = FString(TEXT("The Plaza, Years Later"));
			Beat.Objective = FString(TEXT("The plaza gets a second line on its plaque. Pick the line it should carry."));
			Beat.Trigger = FName(TEXT("TRG_T3_PlaqueLine"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the second line the plaza's plaque should carry (D.pick)"));
			Beat.OnStart = FString(TEXT("A second line, for the plaza's plaque. Three lines, one stone."));
			Beat.OnDone = FString(TEXT("The line is right. The plaza remembers the donor who paid with a life."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t3e_kept_name")));
			Beat.ReadsFlags.Add(FName(TEXT("t3e_renamed")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T4"));
		Trial.ChapterId = FName(TEXT("T4"));
		Trial.Name = FString(TEXT("The Elevated Extension"));
		Trial.Map = FName(TEXT("L_Trial4_Elevated1960s"));
		Trial.EntryState = ETimelineState::S2;
		Trial.PlayAs = FString(TEXT("Death Squad operative (Unit 14)"));
		Trial.ReturnChapter = FName(TEXT("11b"));
		Trial.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		Trial.ReturnState = ETimelineState::S2a;
		Trial.OpenFlag = FName(TEXT("trial4_open"));
		Trial.CompleteFlag = FName(TEXT("trial4_complete"));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T4B.6"));
		Trial.ShiftFrom = ETimelineState::S2;
		Trial.ShiftTo = ETimelineState::S2a;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The site office: the survey is doctored, the foreman is watching, and the papers have to be read right."));
		Trial.Difficulty.Skill = FString(TEXT("Deduction, then stealth \u2014 link the papers, then walk the floodlights."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T4B.5c"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("T3B.12"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T4B.5c and you restart T4B.5c \u2014 the foreman calls the site office and the floodlights reset. Quit without a quick-save and you resume at the Trial 3 snap-back autosave T3B.12."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.1"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("Arrival, 1960s"));
			Beat.Objective = FString(TEXT("1960s Lakemont. The Elevated extension is being built."));
			Beat.Trigger = FName(TEXT("TRG_T4_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("1960s. The Elevated extension is going up. The rebels will use it, one day."));
			Beat.OnDone = FString(TEXT("Suits hidden. You are a surveyor now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.2"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Survey"));
			Beat.Objective = FString(TEXT("Steal the survey. Do not be seen."));
			Beat.Trigger = FName(TEXT("TRG_T4_Survey"));
			Beat.Mechanic = FString(TEXT("stealth: the site office \u2014 the survey is on the desk"));
			Beat.OnStart = FString(TEXT("The site office. The survey, on the desk. Take it."));
			Beat.OnDone = FString(TEXT("Survey in hand. The extension's route, in your pocket."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.2b"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Desk Drawer"));
			Beat.Objective = FString(TEXT("Three papers in the drawer \u2014 the survey, the permit, the invoice. Pick the one that proves the line was condemned."));
			Beat.Trigger = FName(TEXT("TRG_T4_Drawer"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the document that proves the line was condemned (D.pick)"));
			Beat.OnStart = FString(TEXT("The drawer, open. Three papers. One of them condemns the line."));
			Beat.OnDone = FString(TEXT("The survey, in your pocket. The line is condemned, in writing."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.2a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Night Watchman"));
			Beat.Objective = FString(TEXT("The night watchman does his round. Cigarettes, or the truth about the extension."));
			Beat.Trigger = FName(TEXT("TRG_T4_Watchman"));
			Beat.Mechanic = FString(TEXT("dialogue: the watchman \u2014 cigarettes, or the truth"));
			Beat.OnStart = FString(TEXT("The watchman, on his round. He has not seen a surveyor tonight. He has seen you."));
			Beat.OnDone = FString(TEXT("He walks on. The office is yours."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.3"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("Swap the Plans"));
			Beat.Objective = FString(TEXT("Swap the plans. The extension gets built wrong \u2014 and condemned."));
			Beat.Trigger = FName(TEXT("TRG_T4_Plans1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 plan tubes \u2014 swap both, or the build goes ahead"));
			Beat.OnStart = FString(TEXT("Two plan tubes. Swap both. One is not enough."));
			Beat.OnDone = FString(TEXT("Swapped. The extension will be built on a fault that is not there \u2014 and condemned for it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T4_Plans1")));
			Beat.ChecklistLabels.Add(FString(TEXT("plan tube 1: the survey")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T4_Plans2")));
			Beat.ChecklistLabels.Add(FString(TEXT("plan tube 2: the extension")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.3a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Fault Line"));
			Beat.Objective = FString(TEXT("Look at the extension the way the future will. Timeline Sight."));
			Beat.Trigger = FName(TEXT("TRG_T4_Fault"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the extension as the rebels' supply route"));
			Beat.OnStart = FString(TEXT("The extension, finished \u2014 trains full of supplies, running to the rebels."));
			Beat.OnDone = FString(TEXT("That is what you are erasing. Not a bridge. A lifeline, in a war that has not started yet."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.4"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Foreman"));
			Beat.Objective = FString(TEXT("The foreman saw you. Talk him down."));
			Beat.Trigger = FName(TEXT("TRG_T4_Foreman"));
			Beat.Mechanic = FString(TEXT("dialogue: the foreman \u2014 a bribe, a threat, or the truth"));
			Beat.OnStart = FString(TEXT("The foreman: 'You are not a surveyor.'"));
			Beat.OnDone = FString(TEXT("He takes the money. He forgets your face. Men like him always do."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.4a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Crane Operator"));
			Beat.Objective = FString(TEXT("The crane operator asks why the survey is wrong. Warn him the line is condemned, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T4_Crane"));
			Beat.Mechanic = FString(TEXT("dialogue: the crane operator \u2014 warn him the line is condemned, or say nothing"));
			Beat.OnStart = FString(TEXT("The crane operator: 'The survey is wrong. You know it is wrong. Tell me why.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He either walks away from a line that will be condemned, or he keeps working on it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.5"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("Get Out"));
			Beat.Objective = FString(TEXT("Walk out. The site is closing for the day."));
			Beat.Trigger = FName(TEXT("TRG_T4_Out"));
			Beat.Mechanic = FString(TEXT("objective: walk the track, out the gate"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Out the gate. Nobody stops you."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.5a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Last Train"));
			Beat.Objective = FString(TEXT("Look at the extension the way the future will. The last train that will ever run it."));
			Beat.Trigger = FName(TEXT("TRG_T4_LastTrain"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the last train on the extension"));
			Beat.OnStart = FString(TEXT("The extension, finished \u2014 a train, full of supplies, running to the rebels."));
			Beat.OnDone = FString(TEXT("That is the last train. After tonight, there is no line for it to run on."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.5b"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Crane Schedule"));
			Beat.Objective = FString(TEXT("The crane schedule, the survey, the timetable. Link each paper to what it proves."));
			Beat.Trigger = FName(TEXT("TRG_T4_CraneSchedule"));
			Beat.Mechanic = FString(TEXT("puzzle: link each paper to what it proves (D.link)"));
			Beat.OnStart = FString(TEXT("Three papers, on the site office desk. One of them is the lie."));
			Beat.OnDone = FString(TEXT("Linked. The survey is doctored, the schedule is real, and the last train runs tonight."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.5c"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Night Foreman"));
			Beat.Objective = FString(TEXT("The night foreman walks the site. Slip past his round."));
			Beat.Trigger = FName(TEXT("TRG_T4_NightForeman"));
			Beat.Mechanic = FString(TEXT("stealth: the site, at night \u2014 the night foreman walks the floodlights; seen twice and he calls the site office (fail: restart the beat)"));
			Beat.OnStart = FString(TEXT("The floodlights sweep the site. The foreman walks his round."));
			Beat.OnDone = FString(TEXT("Past him. The site office is dark, and the survey is still on the desk."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.6"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S2 -> S2a, live."));
			Beat.Trigger = FName(TEXT("TRG_T4_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. The Elevated extension is erased."));
			Beat.OnDone = FString(TEXT("S2a The Severed Line. The rebels' supply route is gone."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.6a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Report"));
			Beat.Objective = FString(TEXT("File the report. The line is gone \u2014 and a train will one day run into the gap."));
			Beat.Trigger = FName(TEXT("TRG_T4_Report"));
			Beat.Mechanic = FString(TEXT("objective: file the report \u2014 the line is gone"));
			Beat.OnStart = FString(TEXT("The report: the extension, condemned. File it. The Squad will want it clean."));
			Beat.OnDone = FString(TEXT("Filed. Somewhere in the future, Josh will ride a train onto a line that is not there. That is the handoff \u2014 ch. 11b, the Severed Line."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("The track is gone. The rebels will find out on the train."));
			Beat.Trigger = FName(TEXT("TRG_T4_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: the empty sky where the track was"));
			Beat.OnStart = FString(TEXT("No track. No trains. Josh will be on that line, one day \u2014 and it will dissolve under him."));
			Beat.OnDone = FString(TEXT("TRIAL 4 - COMPLETE. No one was killed. That is not the same as harmless."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7a"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Gap"));
			Beat.Objective = FString(TEXT("Stand where the track was. The crane operator is still on the site \u2014 or he is not."));
			Beat.Trigger = FName(TEXT("TRG_T4_Gap"));
			Beat.Mechanic = FString(TEXT("objective: the gap \u2014 stand where the track was"));
			Beat.OnStart = FString(TEXT("No track. The sky, where steel was."));
			Beat.OnDone = FString(TEXT("The gap is the whole edit. A lifeline, gone \u2014 and the man who operated the crane either knows why, or never will."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t4_warned_operator")));
			Beat.ReadsFlags.Add(FName(TEXT("t4_silent_operator")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7b"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Foreman, Again"));
			Beat.Objective = FString(TEXT("The foreman is back, asking about the men's pay. Pay him for the survey work, or leave him unpaid."));
			Beat.Trigger = FName(TEXT("TRG_T4_Foreman2"));
			Beat.Mechanic = FString(TEXT("dialogue: the foreman, again \u2014 pay him, or leave him unpaid"));
			Beat.OnStart = FString(TEXT("The foreman: 'The line is condemned. Do the men still get paid?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. The men are paid, or they are not \u2014 and the site remembers which."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7c"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Site, in Both Versions"));
			Beat.Objective = FString(TEXT("Look at the site through Timeline Sight, one last time. The extension, and no extension."));
			Beat.Trigger = FName(TEXT("TRG_T4_SiteSight"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the site, in both versions"));
			Beat.OnStart = FString(TEXT("The site, through the Sight. Trains full of supplies, and an empty sky."));
			Beat.OnDone = FString(TEXT("Both versions, at once. The foreman is paid, or he is not \u2014 and the lifeline is gone either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t4b_paid_foreman")));
			Beat.ReadsFlags.Add(FName(TEXT("t4b_left_foreman")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7d"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Crane Operator, Again"));
			Beat.Objective = FString(TEXT("The crane operator is back on the site. Tell him the line is condemned for good, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T4_Operator2"));
			Beat.Mechanic = FString(TEXT("dialogue: the crane operator, again \u2014 tell him, or say nothing"));
			Beat.OnStart = FString(TEXT("The crane operator, back on the site. 'Will they ever rebuild the line?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the line is gone for good, or he keeps waiting for a train that will never come."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7e"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Site, After the Men Leave"));
			Beat.Objective = FString(TEXT("Look at the site after the men leave, through Timeline Sight. The cranes, still. The sky, where steel was."));
			Beat.Trigger = FName(TEXT("TRG_T4_SiteAfter"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the site, after the men leave"));
			Beat.OnStart = FString(TEXT("The site, after the men leave. The cranes, still. The sky, where steel was."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and the lifeline is gone either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t4c_told_operator")));
			Beat.ReadsFlags.Add(FName(TEXT("t4c_silent_operator")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7f"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Foreman's Son"));
			Beat.Objective = FString(TEXT("The foreman's son asks if his father will work the line again."));
			Beat.Trigger = FName(TEXT("TRG_T4_ForemanSon"));
			Beat.Mechanic = FString(TEXT("dialogue: the foreman's son \u2014 tell him, or say nothing"));
			Beat.OnStart = FString(TEXT("The foreman's son, on the site. 'Will my father work the line again? Tell me straight.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the line is gone for good, or he keeps waiting for a train that will never come."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7g"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Site, in the Present"));
			Beat.Objective = FString(TEXT("Look at the site in the present, through Timeline Sight. The line is gone, and the yard has not changed back."));
			Beat.Trigger = FName(TEXT("TRG_T4_SitePresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the site, in the present"));
			Beat.OnStart = FString(TEXT("The site, in the present. The cranes, still. The sky, where steel was."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and the lifeline is gone either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t4d_told_son")));
			Beat.ReadsFlags.Add(FName(TEXT("t4d_silent_son")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7h"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Crane Operator's Daughter"));
			Beat.Objective = FString(TEXT("The crane operator's daughter asks if the line will ever come back."));
			Beat.Trigger = FName(TEXT("TRG_T4_Daughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the crane operator's daughter \u2014 tell her no, or say nothing"));
			Beat.OnStart = FString(TEXT("The crane operator's daughter, at the yard gate. Her father still walks to the yard every morning."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the line is gone, or she keeps waiting for the cranes to move."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T4B.7i"));
			Beat.TrialId = FName(TEXT("T4"));
			Beat.ChapterId = FName(TEXT("T4"));
			Beat.Name = FString(TEXT("The Yard, in the Present"));
			Beat.Objective = FString(TEXT("Look at the yard in the present, through Timeline Sight. The cranes are still, and the gate is open."));
			Beat.Trigger = FName(TEXT("TRG_T4_YardPresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the yard, in the present"));
			Beat.OnStart = FString(TEXT("The yard, in the present. The cranes, still. The sky, where steel was."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not, and the lifeline is gone either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t4e_told_daughter")));
			Beat.ReadsFlags.Add(FName(TEXT("t4e_silent_daughter")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T5"));
		Trial.ChapterId = FName(TEXT("T5"));
		Trial.Name = FString(TEXT("The Judge"));
		Trial.Map = FName(TEXT("L_Trial5_Courthouse1980s"));
		Trial.EntryState = ETimelineState::S2a;
		Trial.PlayAs = FString(TEXT("Death Squad operative (Unit 14)"));
		Trial.ReturnChapter = FName(TEXT("12"));
		Trial.ReturnMap = FName(TEXT("L_Josh_FAR"));
		Trial.ReturnState = ETimelineState::S3;
		Trial.OpenFlag = FName(TEXT("trial5_open"));
		Trial.CompleteFlag = FName(TEXT("trial5_complete"));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T5B.6"));
		Trial.ShiftFrom = ETimelineState::S2a;
		Trial.ShiftTo = ETimelineState::S3;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The archive: two copies of the decree, and one swap is not enough \u2014 the second copy is in her chambers."));
		Trial.Difficulty.Skill = FString(TEXT("Deduction and patience \u2014 the right seal, the right file, no rush."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T5B.5b"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("T4B.7"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T5B.5b and you restart T5B.5b \u2014 the clerk rejects the decree and the chambers reset. Quit without a quick-save and you resume at the Trial 4 snap-back autosave T4B.7."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.1"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("Arrival, 1980s"));
			Beat.Objective = FString(TEXT("1980s Lakemont. The courthouse, before the decree."));
			Beat.Trigger = FName(TEXT("TRG_T5_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("1980s. A judge is about to write the ruling that blocks martial law."));
			Beat.OnDone = FString(TEXT("Suits hidden. You are a clerk now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.2"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Archive"));
			Beat.Objective = FString(TEXT("Find the ruling in the archive. Do not be seen."));
			Beat.Trigger = FName(TEXT("TRG_T5_Archive"));
			Beat.Mechanic = FString(TEXT("stealth: the archive \u2014 the ruling is in the red box"));
			Beat.OnStart = FString(TEXT("The archive. Dust, and the red box."));
			Beat.OnDone = FString(TEXT("The ruling, in your hands. It would have stopped the decree."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.2a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Judge Herself"));
			Beat.Objective = FString(TEXT("The judge is in the archive, looking for the same box. Help her, or misdirect her."));
			Beat.Trigger = FName(TEXT("TRG_T5_Judge"));
			Beat.Mechanic = FString(TEXT("dialogue: the judge \u2014 help her, or point her at the wrong shelf"));
			Beat.OnStart = FString(TEXT("The judge, in the archive. She is looking for the red box. So are you."));
			Beat.OnDone = FString(TEXT("She is gone, down the aisle. The red box is still in your hands."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.3"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("Swap the Ruling"));
			Beat.Objective = FString(TEXT("Swap the ruling for a blank. The decree goes through."));
			Beat.Trigger = FName(TEXT("TRG_T5_Swap1"));
			Beat.Mechanic = FString(TEXT("checklist: 2 files \u2014 the ruling, and the judge's notes"));
			Beat.OnStart = FString(TEXT("Two files. The ruling, and her notes. Swap both."));
			Beat.OnDone = FString(TEXT("Swapped. The decree will go through, and no one will know why it did not stop."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T5_Swap1")));
			Beat.ChecklistLabels.Add(FString(TEXT("the ruling")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T5_Swap2")));
			Beat.ChecklistLabels.Add(FString(TEXT("the judge's notes")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.3a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Second Copy"));
			Beat.Objective = FString(TEXT("A second copy, in her chambers. Swap it too, or the decree still fails."));
			Beat.Trigger = FName(TEXT("TRG_T5_SecondCopy"));
			Beat.Mechanic = FString(TEXT("stealth: the chambers \u2014 the second copy, in her desk"));
			Beat.OnStart = FString(TEXT("A second copy. In her chambers. One swap is not enough."));
			Beat.OnDone = FString(TEXT("Both copies swapped. The decree will go through, and no one will know why it did not stop."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.4"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Clerk"));
			Beat.Objective = FString(TEXT("The clerk asks what you are doing. Answer her."));
			Beat.Trigger = FName(TEXT("TRG_T5_Clerk"));
			Beat.Mechanic = FString(TEXT("dialogue: the clerk \u2014 she is doing her job, and you are not"));
			Beat.OnStart = FString(TEXT("The clerk: 'That box is not yours.'"));
			Beat.OnDone = FString(TEXT("You are a clerk, too. She believes you. She should not have."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.4a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Docket"));
			Beat.Objective = FString(TEXT("Check the docket. What is the decree's next case?"));
			Beat.Trigger = FName(TEXT("TRG_T5_Docket"));
			Beat.Mechanic = FString(TEXT("objective: the docket \u2014 the decree's next case"));
			Beat.OnStart = FString(TEXT("The docket. The decree's next case, already listed."));
			Beat.OnDone = FString(TEXT("The next case is a protest permit. It will be denied now. The decree does not stop at one ruling."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.5"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Chambers"));
			Beat.Objective = FString(TEXT("Leave through the chambers. Do not run."));
			Beat.Trigger = FName(TEXT("TRG_T5_Chambers"));
			Beat.Mechanic = FString(TEXT("objective: walk out through the chambers"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Out. The courthouse does not know what it lost."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.5a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Judge's Note"));
			Beat.Objective = FString(TEXT("Her handwritten note, on the desk. Take it, or leave it where she will find it."));
			Beat.Trigger = FName(TEXT("TRG_T5_Note"));
			Beat.Mechanic = FString(TEXT("dialogue: the judge's note \u2014 take it, or leave it"));
			Beat.OnStart = FString(TEXT("A note, in her hand. 'The decree must not pass. The city is not a courtroom.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. The note is either in your pocket, or on her desk where she will find it and wonder."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.5b"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Judge's Seal"));
			Beat.Objective = FString(TEXT("The decree needs the judge's seal to file. Pick the seal she actually uses."));
			Beat.Trigger = FName(TEXT("TRG_T5_JudgeSeal"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the seal the judge actually uses (D.pick)"));
			Beat.OnStart = FString(TEXT("Three seals, in the chambers drawer. One of them is hers."));
			Beat.OnDone = FString(TEXT("Sealed. The small brass seal, worn smooth \u2014 the decree files cleanly."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.6"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S2a -> S3, live."));
			Beat.Trigger = FName(TEXT("TRG_T5_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. Martial law is declared."));
			Beat.OnDone = FString(TEXT("S3 Martial Law. Checkpoints, curfews, the wall."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.6a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Decree, Read Aloud"));
			Beat.Objective = FString(TEXT("The decree is read on the courthouse steps. Hear the crowd."));
			Beat.Trigger = FName(TEXT("TRG_T5_Decree"));
			Beat.Mechanic = FString(TEXT("objective: the decree, read aloud \u2014 hear the crowd"));
			Beat.OnStart = FString(TEXT("On the steps, a clerk reads the decree. The crowd is quiet."));
			Beat.OnDone = FString(TEXT("Martial law, read aloud. The F.A.R. will rise because of this \u2014 and Josh will be recruited because of it. That is the handoff \u2014 ch. 12."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("The decree is on every screen. You wrote it, in a way."));
			Beat.Trigger = FName(TEXT("TRG_T5_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: the screens \u2014 the President's decree, everywhere"));
			Beat.OnStart = FString(TEXT("The decree, on every screen. You swapped two files, and a city changed."));
			Beat.OnDone = FString(TEXT("TRIAL 5 - COMPLETE. The F.A.R. will rise because of this. So will the wall."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7a"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The First Checkpoint"));
			Beat.Objective = FString(TEXT("The first checkpoint, on the courthouse steps. The judge's note is in your pocket \u2014 or it is not."));
			Beat.Trigger = FName(TEXT("TRG_T5_Checkpoint"));
			Beat.Mechanic = FString(TEXT("objective: the first checkpoint \u2014 martial law, on the courthouse steps"));
			Beat.OnStart = FString(TEXT("A checkpoint, on the steps. The decree, already enforced."));
			Beat.OnDone = FString(TEXT("The checkpoint is the whole edit. The note you took \u2014 or left \u2014 is the only thing in the city that says what she meant."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t5_took_note")));
			Beat.ReadsFlags.Add(FName(TEXT("t5_left_note")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7b"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Clerk, Again"));
			Beat.Objective = FString(TEXT("The clerk is back, asking about the ruling she filed. Tell her the truth, or lie to her."));
			Beat.Trigger = FName(TEXT("TRG_T5_Clerk2"));
			Beat.Mechanic = FString(TEXT("dialogue: the clerk, again \u2014 tell her the truth, or lie"));
			Beat.OnStart = FString(TEXT("The clerk: 'The ruling. Was it real? I filed it. I need to know.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows, or she does not \u2014 and the decree goes through either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7c"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Docket's Second Case"));
			Beat.Objective = FString(TEXT("The docket lists the decree's next case. Pick the case it kills first."));
			Beat.Trigger = FName(TEXT("TRG_T5_Docket2"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the case the decree kills first (D.pick)"));
			Beat.OnStart = FString(TEXT("Three cases on the docket. One of them is the protest permit."));
			Beat.OnDone = FString(TEXT("The permit. The decree does not stop at one ruling \u2014 the march is already illegal."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7d"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Judge, Again"));
			Beat.Objective = FString(TEXT("The judge is back in the archive. Tell her the ruling was swapped, or lie to her."));
			Beat.Trigger = FName(TEXT("TRG_T5_Judge2"));
			Beat.Mechanic = FString(TEXT("dialogue: the judge, again \u2014 tell her the truth, or lie"));
			Beat.OnStart = FString(TEXT("The judge, back in the archive. 'Can the decree be undone? Tell me it can.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the ruling was swapped, or she keeps believing the law still holds."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7e"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Judge's Next Ruling"));
			Beat.Objective = FString(TEXT("The judge has three rulings drafted. Pick the one she would write next."));
			Beat.Trigger = FName(TEXT("TRG_T5_Ruling2"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the ruling the judge would write next (D.pick)"));
			Beat.OnStart = FString(TEXT("Three rulings, drafted. One of them can stop a decree. The other two cannot."));
			Beat.OnDone = FString(TEXT("The injunction. She would try to stop it in court, while there is still a court to stop it in."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t5c_told_judge")));
			Beat.ReadsFlags.Add(FName(TEXT("t5c_lied_judge")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7f"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Clerk's Daughter"));
			Beat.Objective = FString(TEXT("The clerk's daughter asks what her mother filed that day."));
			Beat.Trigger = FName(TEXT("TRG_T5_Daughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the clerk's daughter \u2014 tell her the truth, or lie"));
			Beat.OnStart = FString(TEXT("The clerk's daughter, in the archive. 'What did my mother file that day? I want to know what she signed.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the truth about the file, or she keeps believing the law still holds."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7g"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Docket's Third Case"));
			Beat.Objective = FString(TEXT("The docket lists the decree's next case. Pick the case it kills next."));
			Beat.Trigger = FName(TEXT("TRG_T5_Docket3"));
			Beat.Mechanic = FString(TEXT("puzzle: pick the case the decree kills next (D.pick)"));
			Beat.OnStart = FString(TEXT("Three cases on the docket. One of them is the march's permit."));
			Beat.OnDone = FString(TEXT("The permit. The decree does not stop at one ruling \u2014 the march is next."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t5d_told_daughter")));
			Beat.ReadsFlags.Add(FName(TEXT("t5d_lied_daughter")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7h"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The March, Years Later"));
			Beat.Objective = FString(TEXT("A marcher from the plaza asks if the permit renewal ever came through."));
			Beat.Trigger = FName(TEXT("TRG_T5_Marcher"));
			Beat.Mechanic = FString(TEXT("dialogue: the marcher \u2014 tell her it came through, or lie"));
			Beat.OnStart = FString(TEXT("A marcher, at the courthouse steps. She marched for a year, and the decree never lifted."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the permit came through, or she keeps believing the decree still holds."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T5B.7i"));
			Beat.TrialId = FName(TEXT("T5"));
			Beat.ChapterId = FName(TEXT("T5"));
			Beat.Name = FString(TEXT("The Courthouse, in the Present"));
			Beat.Objective = FString(TEXT("Look at the courthouse in the present, through Timeline Sight. The march is on the docket."));
			Beat.Trigger = FName(TEXT("TRG_T5_CourthousePresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the courthouse, in the present"));
			Beat.OnStart = FString(TEXT("The courthouse, in the present. The docket, and the march's permit, renewed."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not, and the march happened either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t5e_told_marcher")));
			Beat.ReadsFlags.Add(FName(TEXT("t5e_lied_marcher")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T6"));
		Trial.ChapterId = FName(TEXT("T6"));
		Trial.Name = FString(TEXT("The Family"));
		Trial.Map = FName(TEXT("L_Trial6_Family1990s"));
		Trial.EntryState = ETimelineState::S3;
		Trial.PlayAs = FString(TEXT("Death Squad operative (Unit 14)"));
		Trial.ReturnChapter = FName(TEXT("13c"));
		Trial.ReturnMap = FName(TEXT("L_Josh_Riverside"));
		Trial.ReturnState = ETimelineState::S3a;
		Trial.OpenFlag = FName(TEXT("trial6_open"));
		Trial.CompleteFlag = FName(TEXT("trial6_complete"));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T6B.6"));
		Trial.ShiftFrom = ETimelineState::S3;
		Trial.ShiftTo = ETimelineState::S3a;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The house: the edit is personal, the family is right there, and the street is watching."));
		Trial.Difficulty.Skill = FString(TEXT("Timing \u2014 the van, the car, the street; move between the moments."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T6B.5b"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("T5B.7"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T6B.5b and you restart T6B.5b \u2014 the father sees you at his door and the street resets. Quit without a quick-save and you resume at the Trial 5 snap-back autosave T5B.7."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.1"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("Arrival, 1990s"));
			Beat.Objective = FString(TEXT("1990s Lakemont. A family is about to move here."));
			Beat.Trigger = FName(TEXT("TRG_T6_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("1990s. Josh's parents are about to move to Lakemont. Rivers wants them never to."));
			Beat.OnDone = FString(TEXT("Suits hidden. You are a postman now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.2"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Job Letter"));
			Beat.Objective = FString(TEXT("Intercept the job letter. It is the reason they move."));
			Beat.Trigger = FName(TEXT("TRG_T6_Letter"));
			Beat.Mechanic = FString(TEXT("stealth: the post office \u2014 the letter is in the morning sort"));
			Beat.OnStart = FString(TEXT("The post office. The job letter, in the morning sort."));
			Beat.OnDone = FString(TEXT("Letter in hand. The job that would have brought them here."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.2a"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Postman's Round"));
			Beat.Objective = FString(TEXT("The postman is proud of his round. Keep him talking while the letter is palmed."));
			Beat.Trigger = FName(TEXT("TRG_T6_Postman"));
			Beat.Mechanic = FString(TEXT("dialogue: the postman \u2014 his round, or the weather"));
			Beat.OnStart = FString(TEXT("The postman, sorting the morning mail. Thirty years on this round."));
			Beat.OnDone = FString(TEXT("He walks on, proud of his round. The job letter is in your pocket."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.3"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("Swap the Letter"));
			Beat.Objective = FString(TEXT("Swap it for a rejection. They never move."));
			Beat.Trigger = FName(TEXT("TRG_T6_Swap"));
			Beat.Mechanic = FString(TEXT("hold (3 s): swap the letter \u2014 a rejection, in the same envelope"));
			Beat.OnStart = FString(TEXT("The envelope. The rejection, inside. Seal it."));
			Beat.OnDone = FString(TEXT("Swapped. They will stay where they are. Josh will never be born here."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.4"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Moving Van"));
			Beat.Objective = FString(TEXT("Redirect the van. It is already on the road."));
			Beat.Trigger = FName(TEXT("TRG_T6_Van"));
			Beat.Mechanic = FString(TEXT("dialogue: the driver \u2014 a wrong address, a better job, a lie"));
			Beat.OnStart = FString(TEXT("The driver: 'Riverside? I have never heard of it.'"));
			Beat.OnDone = FString(TEXT("He turns the van around. The furniture goes back. So does their life."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.4a"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Van's Cargo"));
			Beat.Objective = FString(TEXT("Look in the van. A crib, a lamp, a box marked with a boy's name."));
			Beat.Trigger = FName(TEXT("TRG_T6_Cargo"));
			Beat.Mechanic = FString(TEXT("objective: look in the van \u2014 a family's life, packed"));
			Beat.OnStart = FString(TEXT("The van, open. A crib. A lamp. A box, in a child's handwriting: Josh's room."));
			Beat.OnDone = FString(TEXT("You close the doors. You did not hurt anyone. You erased a childhood. That is worse, somehow."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.4b"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Neighbour"));
			Beat.Objective = FString(TEXT("A neighbour asks if the family is moving in. Tell her they changed their minds, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T6_Neighbour"));
			Beat.Mechanic = FString(TEXT("dialogue: the neighbour \u2014 tell her they changed their minds, or say nothing"));
			Beat.OnStart = FString(TEXT("A neighbour, with a pie. 'Are they moving in? I was going to bring this over.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She either knows the family is not coming, or she waits with a pie for people who will never arrive."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.5"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The House"));
			Beat.Objective = FString(TEXT("Look at the house they will never live in."));
			Beat.Trigger = FName(TEXT("TRG_T6_House"));
			Beat.Mechanic = FString(TEXT("objective: the empty house, on Josh's street"));
			Beat.OnStart = FString(TEXT("The house. Empty. It will belong to someone else now."));
			Beat.OnDone = FString(TEXT("You did not hurt anyone. You erased a childhood. That is worse, somehow."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.5a"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The For Sale Sign"));
			Beat.Objective = FString(TEXT("The house gets a For Sale sign. It will belong to someone else now."));
			Beat.Trigger = FName(TEXT("TRG_T6_Sign"));
			Beat.Mechanic = FString(TEXT("objective: the For Sale sign \u2014 the house, on the market"));
			Beat.OnStart = FString(TEXT("A sign, in the yard. For Sale."));
			Beat.OnDone = FString(TEXT("The sign is the whole edit. A house, a street, a childhood \u2014 on the market."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.5b"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Car, Coming Back"));
			Beat.Objective = FString(TEXT("The family's car is coming back up the street. Be gone before it turns in."));
			Beat.Trigger = FName(TEXT("TRG_T6_Street1"));
			Beat.Mechanic = FString(TEXT("checklist: 3 turns \u2014 leave the street before the car turns in (fail: the father sees you at his door, restart the beat)"));
			Beat.OnStart = FString(TEXT("Headlights, at the end of the street. The father changed his mind."));
			Beat.OnDone = FString(TEXT("Gone. The car turns into the drive, and the street is empty behind it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T6_Street1")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 1: the alley")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T6_Street2")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 2: the corner store")));
			Beat.ChecklistTriggers.Add(FName(TEXT("TRG_T6_Street3")));
			Beat.ChecklistLabels.Add(FString(TEXT("turn 3: the bus stop")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.6"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S3 -> S3a, live."));
			Beat.Trigger = FName(TEXT("TRG_T6_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. Josh's street rewrites itself."));
			Beat.OnDone = FString(TEXT("S3a No Home. His mom is a stranger. His room belongs to someone else."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.6a"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Stranger's Porch Light"));
			Beat.Objective = FString(TEXT("The house, with strangers in it. A porch light comes on."));
			Beat.Trigger = FName(TEXT("TRG_T6_Porch"));
			Beat.Mechanic = FString(TEXT("objective: the house, with strangers in it \u2014 a porch light comes on"));
			Beat.OnStart = FString(TEXT("The house. A porch light comes on. Someone else lives here now."));
			Beat.OnDone = FString(TEXT("The light stays on. Josh will come home to that light one day, and his mom will be a stranger. That is the handoff \u2014 ch. 13c."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("No one was hurt. A life was still taken."));
			Beat.Trigger = FName(TEXT("TRG_T6_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: the stranger's house \u2014 Josh's house, not his"));
			Beat.OnStart = FString(TEXT("The house, with strangers in it. Josh will come home to this, one day."));
			Beat.OnDone = FString(TEXT("TRIAL 6 - COMPLETE. The most personal ripple. No one was killed."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7a"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The New Family"));
			Beat.Objective = FString(TEXT("Look at the house through Timeline Sight. The family who lives there now."));
			Beat.Trigger = FName(TEXT("TRG_T6_NewFamily"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the family who lives in Josh's house now"));
			Beat.OnStart = FString(TEXT("The house, through the Sight. A family, at dinner. Not Josh's family."));
			Beat.OnDone = FString(TEXT("They are happy here. That is the worst part \u2014 the edit worked, and someone else got the childhood."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t6_told_neighbour")));
			Beat.ReadsFlags.Add(FName(TEXT("t6_silent_neighbour")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7b"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Neighbour, Again"));
			Beat.Objective = FString(TEXT("The neighbour is back, with the pie. Reassure her the family is happy where they are, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T6_Neighbour2"));
			Beat.Mechanic = FString(TEXT("dialogue: the neighbour, again \u2014 reassure her, or say nothing"));
			Beat.OnStart = FString(TEXT("The neighbour, with the pie. 'Are they happy, where they went? I made this for them.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She eats the pie herself, or she keeps waiting \u2014 and the house is sold either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7c"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Porch Light, in Both Versions"));
			Beat.Objective = FString(TEXT("Look at the house through Timeline Sight, one last time. The porch light, in both versions."));
			Beat.Trigger = FName(TEXT("TRG_T6_PorchSight"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the porch light, in both versions"));
			Beat.OnStart = FString(TEXT("The house, through the Sight. A porch light on, and a porch light off."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not \u2014 and someone else got the childhood either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t6b_reassured")));
			Beat.ReadsFlags.Add(FName(TEXT("t6b_silent2")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7d"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The New Family's Boy"));
			Beat.Objective = FString(TEXT("The new family's boy is playing in the yard. Tell him about the family who almost lived here, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T6_Boy2"));
			Beat.Mechanic = FString(TEXT("dialogue: the new family's boy \u2014 tell him, or say nothing"));
			Beat.OnStart = FString(TEXT("The new family's boy, playing in the yard. 'Did anyone live here before us?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows a family almost lived here, or he keeps playing in a yard whose story he will never hear."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7e"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The House, at Dusk"));
			Beat.Objective = FString(TEXT("Look at the house at dusk, through Timeline Sight. The porch light comes on for someone else's family."));
			Beat.Trigger = FName(TEXT("TRG_T6_HouseDusk"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the house, at dusk"));
			Beat.OnStart = FString(TEXT("The house, at dusk. The porch light comes on for someone else's family."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and someone else got the childhood either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t6c_told_boy")));
			Beat.ReadsFlags.Add(FName(TEXT("t6c_silent_boy")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7f"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Boy, Grown"));
			Beat.Objective = FString(TEXT("The boy is older now, and asks who lived in the house before him."));
			Beat.Trigger = FName(TEXT("TRG_T6_Grown"));
			Beat.Mechanic = FString(TEXT("dialogue: the boy, grown \u2014 tell him, or say nothing"));
			Beat.OnStart = FString(TEXT("The boy, older now, in the yard. 'Who lived in this house before us? Was it a family like mine?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows a family lived here, or he keeps asking the walls."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7g"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The House, in the Present"));
			Beat.Objective = FString(TEXT("Look at the house in the present, through Timeline Sight. The family inside has not changed."));
			Beat.Trigger = FName(TEXT("TRG_T6_HousePresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the house, in the present"));
			Beat.OnStart = FString(TEXT("The house, in the present. The porch light comes on for the family inside."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and someone else got the childhood either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t6d_told_grown")));
			Beat.ReadsFlags.Add(FName(TEXT("t6d_silent_grown")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7h"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The New Family's Daughter"));
			Beat.Objective = FString(TEXT("The new family's daughter asks who lived in the house before them."));
			Beat.Trigger = FName(TEXT("TRG_T6_Daughter"));
			Beat.Mechanic = FString(TEXT("dialogue: the new family's daughter \u2014 tell her, or say nothing"));
			Beat.OnStart = FString(TEXT("The new family's daughter, in the yard. She found a nail where a picture hung."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows a family lived here, or she keeps asking the walls."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T6B.7i"));
			Beat.TrialId = FName(TEXT("T6"));
			Beat.ChapterId = FName(TEXT("T6"));
			Beat.Name = FString(TEXT("The Porch, in the Present"));
			Beat.Objective = FString(TEXT("The new family leaves something on the porch to mark the house as theirs. Pick what they leave."));
			Beat.Trigger = FName(TEXT("TRG_T6_PorchPresent"));
			Beat.Mechanic = FString(TEXT("puzzle: pick what the new family leaves on the porch (D.pick)"));
			Beat.OnStart = FString(TEXT("Three things on the porch. One of them says this house is theirs now."));
			Beat.OnDone = FString(TEXT("The plant is right. They put down roots, and the house keeps them."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1000.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t6e_told_daughter")));
			Beat.ReadsFlags.Add(FName(TEXT("t6e_silent_daughter")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	{
		FEchoTrialSpec Trial;
		Trial.TrialId = FName(TEXT("T7"));
		Trial.ChapterId = FName(TEXT("T7"));
		Trial.Name = FString(TEXT("The Mayor"));
		Trial.Map = FName(TEXT("L_Trial7_CityHall"));
		Trial.EntryState = ETimelineState::S3a;
		Trial.PlayAs = FString(TEXT("Death Squad operative (Unit 14)"));
		Trial.ReturnChapter = FName(TEXT("15"));
		Trial.ReturnMap = FName(TEXT("L_Josh_Campus"));
		Trial.ReturnState = ETimelineState::S4;
		Trial.OpenFlag = FName(TEXT("trial7_open"));
		Trial.CompleteFlag = FName(TEXT("trial7_complete"));
		Trial.DetourChapter = NAME_None;
		Trial.DetourMap = NAME_None;
		Trial.DetourFromBeat = NAME_None;
		Trial.ShiftBeatId = FName(TEXT("T7B.6"));
		Trial.ShiftFrom = ETimelineState::S3a;
		Trial.ShiftTo = ETimelineState::S4;
		Trial.ShiftSeconds = 12.0f;
		Trial.ShiftHeadacheCost = 25.0f;
		Trial.Difficulty.HardPart = FString(TEXT("The deal: burn the only copy while the aide watches, and the Guard is already moving."));
		Trial.Difficulty.Skill = FString(TEXT("Stealth and nerve \u2014 take the second copy too, then walk out like you belong."));
		Trial.Difficulty.RetryFrom = FName(TEXT("T7B.5b"));
		Trial.Difficulty.WorstCaseResume = FName(TEXT("T6B.7"));
		Trial.Difficulty.RetryCost = FString(TEXT("Fail T7B.5b and you restart T7B.5b \u2014 the wrong list burns and the desk resets. Quit without a quick-save and you resume at the Trial 6 snap-back autosave T6B.7."));
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.1"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("Arrival, City Hall"));
			Beat.Objective = FString(TEXT("City Hall, before the protest. A mayor who would negotiate."));
			Beat.Trigger = FName(TEXT("TRG_T7_Arrival"));
			Beat.Mechanic = FString(TEXT("hold (1.5 s) \u2014 the portal folds shut"));
			Beat.OnStart = FString(TEXT("City Hall. A mayor is about to offer the protesters a deal."));
			Beat.OnDone = FString(TEXT("Suits hidden. You are an aide now."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-2000.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.2"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Plaza"));
			Beat.Objective = FString(TEXT("Blend in on the plaza. The protest is building."));
			Beat.Trigger = FName(TEXT("TRG_T7_Plaza"));
			Beat.Mechanic = FString(TEXT("stealth: the plaza \u2014 do not stand out, do not be seen twice"));
			Beat.OnStart = FString(TEXT("The plaza. People, signs, a crowd that does not know what is coming."));
			Beat.OnDone = FString(TEXT("You are in. Nobody has looked at you twice."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.2a"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Protester"));
			Beat.Objective = FString(TEXT("A protester asks what the mayor will offer. Lie to her face."));
			Beat.Trigger = FName(TEXT("TRG_T7_Protester"));
			Beat.Mechanic = FString(TEXT("dialogue: the protester \u2014 the deal, or the truth"));
			Beat.OnStart = FString(TEXT("A protester, with a sign. 'What will he offer us? Do you know?'"));
			Beat.OnDone = FString(TEXT("She believes you \u2014 or she believes the march. Either way, she is walking into what you made."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.3"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Deal"));
			Beat.Objective = FString(TEXT("Find the deal. It is on the mayor's desk."));
			Beat.Trigger = FName(TEXT("TRG_T7_Deal"));
			Beat.Mechanic = FString(TEXT("dialogue: the mayor's aide \u2014 she trusts you, and she should not"));
			Beat.OnStart = FString(TEXT("The aide: 'The mayor will offer them a deal. Peace, for a price.'"));
			Beat.OnDone = FString(TEXT("The deal, in your hands. It would have worked."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.4"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("Burn the Deal"));
			Beat.Objective = FString(TEXT("Burn the deal. The crackdown happens instead."));
			Beat.Trigger = FName(TEXT("TRG_T7_Burn"));
			Beat.Mechanic = FString(TEXT("hold (3 s): burn the deal \u2014 the only copy"));
			Beat.OnStart = FString(TEXT("The paper. The flame. The only copy."));
			Beat.OnDone = FString(TEXT("Burned. The mayor will have nothing to offer. The Guard will do the rest."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.4a"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Aide's Copy"));
			Beat.Objective = FString(TEXT("The aide has a second copy of the deal in her bag. Take it too."));
			Beat.Trigger = FName(TEXT("TRG_T7_Bag"));
			Beat.Mechanic = FString(TEXT("stealth: the aide's bag \u2014 the second copy, folded small"));
			Beat.OnStart = FString(TEXT("Her bag. A second copy, folded small. One burn is not enough."));
			Beat.OnDone = FString(TEXT("Both copies gone. The mayor will have nothing to offer. The Guard will do the rest."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.4b"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Mayor's Speech"));
			Beat.Objective = FString(TEXT("The mayor's prepared speech, on his desk. Read what he was going to say."));
			Beat.Trigger = FName(TEXT("TRG_T7_Speech"));
			Beat.Mechanic = FString(TEXT("objective: the mayor's speech \u2014 read what he was going to say"));
			Beat.OnStart = FString(TEXT("The speech, on his desk. 'We can do better than a crackdown.'"));
			Beat.OnDone = FString(TEXT("He was going to say it. He will never get the chance. The paper burns with the deal."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.5"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Garage"));
			Beat.Objective = FString(TEXT("Leave through the garage. Do not run."));
			Beat.Trigger = FName(TEXT("TRG_T7_Garage"));
			Beat.Mechanic = FString(TEXT("objective: walk out through the garage"));
			Beat.OnStart = FString(TEXT(""));
			Beat.OnDone = FString(TEXT("Out. City Hall does not know what it lost."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.5a"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Aide, Crying"));
			Beat.Objective = FString(TEXT("The aide realises the deal is gone. Comfort her, or walk past."));
			Beat.Trigger = FName(TEXT("TRG_T7_Aide"));
			Beat.Mechanic = FString(TEXT("dialogue: the aide, crying \u2014 comfort her, or walk past"));
			Beat.OnStart = FString(TEXT("The aide, crying. 'The deal was real. I held it. Where did it go?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She either believes someone cares, or she learns that no one in this building does."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.5b"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Guard's List"));
			Beat.Objective = FString(TEXT("Three lists on the sergeant's desk. Pick the one that is tonight's list."));
			Beat.Trigger = FName(TEXT("TRG_T7_GuardList"));
			Beat.Mechanic = FString(TEXT("puzzle: pick tonight's crackdown list (D.pick)"));
			Beat.OnStart = FString(TEXT("Three lists, one desk. The crackdown has a list, and it is tonight's."));
			Beat.OnDone = FString(TEXT("The typed list, fresh ink. The names on it are the crowd on the steps."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -1000.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.6"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("Snap-Back"));
			Beat.Objective = FString(TEXT("The portal pulls you home. S3a -> S4, live."));
			Beat.Trigger = FName(TEXT("TRG_T7_Shift"));
			Beat.Mechanic = FString(TEXT("shift: the live ripple, 12 s, +25 headache"));
			Beat.OnStart = FString(TEXT("The wave comes. The crackdown happens."));
			Beat.OnDone = FString(TEXT("S4 Lockdown. The campus is sealed. The spiders patrol."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.6a"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Crowd, Boxed In"));
			Beat.Objective = FString(TEXT("The Guard boxes the crowd in. Watch from the steps."));
			Beat.Trigger = FName(TEXT("TRG_T7_Boxed"));
			Beat.Mechanic = FString(TEXT("objective: the Guard boxes the crowd in \u2014 watch from the steps"));
			Beat.OnStart = FString(TEXT("From the steps: the Guard, moving in. The crowd has nowhere to go."));
			Beat.OnDone = FString(TEXT("Boxed in. The crackdown you made. Ava will die on comms in the middle of it \u2014 ch. 15. That is the handoff."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("Aftermath"));
			Beat.Objective = FString(TEXT("The Guard boxes the crowd in. You made that happen."));
			Beat.Trigger = FName(TEXT("TRG_T7_Aftermath"));
			Beat.Mechanic = FString(TEXT("objective: the sealed campus \u2014 alarms, spiders, silence"));
			Beat.OnStart = FString(TEXT("Alarms. Spiders. Silence where a crowd was."));
			Beat.OnDone = FString(TEXT("TRIAL 7 - COMPLETE. The last edit. The war is now a lockdown."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 0.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7a"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Empty Podium"));
			Beat.Objective = FString(TEXT("The podium where the mayor would have spoken. Look at it through Timeline Sight."));
			Beat.Trigger = FName(TEXT("TRG_T7_Podium"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the podium where the mayor would have spoken"));
			Beat.OnStart = FString(TEXT("The podium, empty. A speech, never given."));
			Beat.OnDone = FString(TEXT("The podium is the whole edit. A deal, burned \u2014 and the aide you comforted, or walked past, is the only one who knows it existed."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t7_comforted_aide")));
			Beat.ReadsFlags.Add(FName(TEXT("t7_walked_past")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7b"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Aide, Again"));
			Beat.Objective = FString(TEXT("The aide is still on the steps. Comfort her again, or walk past her again."));
			Beat.Trigger = FName(TEXT("TRG_T7_Aide2"));
			Beat.Mechanic = FString(TEXT("dialogue: the aide, again \u2014 comfort her, or walk past"));
			Beat.OnStart = FString(TEXT("The aide, on the steps. 'The deal was real. I held it. Tell me it was real.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She believes someone saw it, or she learns no one in this building did."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(1500.0, -500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7c"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Podium, in Both Versions"));
			Beat.Objective = FString(TEXT("Look at the podium through Timeline Sight, one last time. The speech, and no speech."));
			Beat.Trigger = FName(TEXT("TRG_T7_PodiumSight"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the podium, in both versions"));
			Beat.OnStart = FString(TEXT("The podium, through the Sight. A mayor speaking, and an empty stage."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not \u2014 and the crackdown happened either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t7b_comforted_again")));
			Beat.ReadsFlags.Add(FName(TEXT("t7b_walked_again")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7d"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Mayor, Again"));
			Beat.Objective = FString(TEXT("The mayor is back in his office. Tell him the deal was burned, or say nothing."));
			Beat.Trigger = FName(TEXT("TRG_T7_Mayor2"));
			Beat.Mechanic = FString(TEXT("dialogue: the mayor, again \u2014 tell him, or say nothing"));
			Beat.OnStart = FString(TEXT("The mayor, back in his office. 'Where is my deal? I had a deal on my desk.'"));
			Beat.OnDone = FString(TEXT("Choice recorded. He knows the deal was burned, or he keeps looking for a paper that no longer exists."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7e"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Podium, at Night"));
			Beat.Objective = FString(TEXT("Look at the podium at night, through Timeline Sight. The speech, never given, in a hall that is empty now."));
			Beat.Trigger = FName(TEXT("TRG_T7_PodiumNight"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the podium, at night"));
			Beat.OnStart = FString(TEXT("The podium, at night. The speech, never given, in a hall that is empty now."));
			Beat.OnDone = FString(TEXT("Both versions, at once. He knows, or he does not, and the crackdown happened either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t7c_told_mayor")));
			Beat.ReadsFlags.Add(FName(TEXT("t7c_silent_mayor")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7f"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Protester, Again"));
			Beat.Objective = FString(TEXT("The protester from the plaza is back, and asks if the deal was ever real."));
			Beat.Trigger = FName(TEXT("TRG_T7_Protester2"));
			Beat.Mechanic = FString(TEXT("dialogue: the protester, again \u2014 tell her the truth, or lie"));
			Beat.OnStart = FString(TEXT("The protester, back on the plaza. 'Was the deal ever real, or did the city just pay to make us go away?'"));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the deal was real, or she keeps believing the march."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7g"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Podium, in the Present"));
			Beat.Objective = FString(TEXT("Look at the podium in the present, through Timeline Sight. The deal was signed, and the city paid it."));
			Beat.Trigger = FName(TEXT("TRG_T7_PodiumPresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: the podium, in the present"));
			Beat.OnStart = FString(TEXT("The podium, in the present. The speech, never given, in a hall that is empty now."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not, and the crackdown happened either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t7d_told_protester")));
			Beat.ReadsFlags.Add(FName(TEXT("t7d_lied_protester")));
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7h"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("The Aide, Years Later"));
			Beat.Objective = FString(TEXT("The mayor's aide is back, and asks if the deal was ever signed."));
			Beat.Trigger = FName(TEXT("TRG_T7_AideLater"));
			Beat.Mechanic = FString(TEXT("dialogue: the aide, years later \u2014 tell her it was never signed, or lie"));
			Beat.OnStart = FString(TEXT("The mayor's aide, on the plaza. She carried the papers, and she never saw the mayor's name."));
			Beat.OnDone = FString(TEXT("Choice recorded. She knows the deal was never signed, or she keeps believing the city paid it."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(-1500.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Trial.Beats.Add(Beat);
		}
		{
			FEchoTrialBeatSpec Beat;
			Beat.BeatId = FName(TEXT("T7B.7i"));
			Beat.TrialId = FName(TEXT("T7"));
			Beat.ChapterId = FName(TEXT("T7"));
			Beat.Name = FString(TEXT("City Hall, in the Present"));
			Beat.Objective = FString(TEXT("Look at City Hall in the present, through Timeline Sight. The deal was never signed, and the city paid it anyway."));
			Beat.Trigger = FName(TEXT("TRG_T7_CityHallPresent"));
			Beat.Mechanic = FString(TEXT("sight: hold (3 s) \u2014 Timeline Sight: City Hall, in the present"));
			Beat.OnStart = FString(TEXT("City Hall, in the present. The podium, empty, and the plaza, paid for."));
			Beat.OnDone = FString(TEXT("Both versions, at once. She knows, or she does not, and the crackdown happened either way."));
			Beat.ScriptRef = FString(TEXT(""));
			Beat.CheckpointLocation = FVector(0.0, 500.0, 120.0);
			Beat.CheckpointYaw = 0.0f;
			Beat.ReadsFlags.Add(FName(TEXT("t7e_told_aide")));
			Beat.ReadsFlags.Add(FName(TEXT("t7e_lied_aide")));
			Trial.Beats.Add(Beat);
		}
		Trials.Add(Trial.TrialId, Trial);
	}
	return Trials;
}

TArray<FEchoTrialChoiceEffect> FEchoTrialsData::BuildChoiceEffects()
{
	TArray<FEchoTrialChoiceEffect> Effects;
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("B03a"));
		Choice.Tag = FName(TEXT("look_away"));
		Choice.Flag = FName(TEXT("cop_wary"));
		Choice.Followup = FString(TEXT("His eyes stay on you a beat too long. The owner will notice."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("B03a"));
		Choice.Tag = FName(TEXT("nod"));
		Choice.Flag = FName(TEXT("cop_nodded"));
		Choice.Followup = FString(TEXT("The officer nods back. He does not stop you."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.10b"));
		Choice.Tag = FName(TEXT("let_him_go"));
		Choice.Flag = FName(TEXT("t2_let_quiet"));
		Choice.Followup = FString(TEXT("Silence. The landlord will hire another man, and the block will never know his name."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.10b"));
		Choice.Tag = FName(TEXT("press_him"));
		Choice.Flag = FName(TEXT("t2_pressed_name"));
		Choice.Followup = FString(TEXT("The landlord's name, in your pocket. In S1a, someone on that block remembers a stranger who asked."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12c"));
		Choice.Tag = FName(TEXT("keep_quiet"));
		Choice.Flag = FName(TEXT("t2b_kept_quiet"));
		Choice.Followup = FString(TEXT("Silence. In S1a, the block never learns the landlord's name."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12c"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t2b_told_tenant"));
		Choice.Followup = FString(TEXT("The tenant knows. In S1a, the block remembers a stranger who told the truth."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12e"));
		Choice.Tag = FName(TEXT("keep_quiet"));
		Choice.Flag = FName(TEXT("t2c_kept_quiet"));
		Choice.Followup = FString(TEXT("Silence. In S1a, the rescue stays anonymous, and the block never learns who pulled the boy out."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12e"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t2c_told_mother"));
		Choice.Followup = FString(TEXT("She knows. In S1a, a mother on the saved block knows a stranger's name."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12g"));
		Choice.Tag = FName(TEXT("let_stone"));
		Choice.Flag = FName(TEXT("t2d_let_stone"));
		Choice.Followup = FString(TEXT("The stone says the name, and the mother reads it aloud again, slower."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12g"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t2d_told_mother2"));
		Choice.Followup = FString(TEXT("The mother says the block will remember the name the right way, and the cornerstone reads it aloud."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12i"));
		Choice.Tag = FName(TEXT("let_family"));
		Choice.Flag = FName(TEXT("t2e_let_family"));
		Choice.Followup = FString(TEXT("The family tells it their way, and the block keeps the name anyway."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.12i"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t2e_told_granddaughter"));
		Choice.Followup = FString(TEXT("The granddaughter says she will tell her children, and the block keeps the name."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.3a"));
		Choice.Tag = FName(TEXT("ask_about_him"));
		Choice.Flag = FName(TEXT("tenant_named_landlord"));
		Choice.Followup = FString(TEXT("The tenant names the landlord's man. In S1a, someone on that block remembers a stranger who asked."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.3a"));
		Choice.Tag = FName(TEXT("warn_her"));
		Choice.Flag = FName(TEXT("tenant_warned"));
		Choice.Followup = FString(TEXT("The tenant runs for the stairs. In S1a, she is the one who warns the others."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.6"));
		Choice.Tag = FName(TEXT("save_building"));
		Choice.Flag = FName(TEXT("saved_building_1978"));
		Choice.Followup = FString(TEXT("The can is stopped. The child is carried out after \u2014 the fire is partial either way."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T2B.6"));
		Choice.Tag = FName(TEXT("save_child"));
		Choice.Flag = FName(TEXT("saved_child_1978"));
		Choice.Followup = FString(TEXT("The child lives. In S1a, someone on that block remembers a stranger in the smoke."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12c"));
		Choice.Tag = FName(TEXT("raise_glass"));
		Choice.Flag = FName(TEXT("t3b_raised_glass"));
		Choice.Followup = FString(TEXT("The toast is yours. In S1b, the plaza remembers its name being celebrated."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12c"));
		Choice.Tag = FName(TEXT("walk_away"));
		Choice.Flag = FName(TEXT("t3b_walked_away"));
		Choice.Followup = FString(TEXT("You walk away. In S1b, the toast goes on without the man it is for."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12e"));
		Choice.Tag = FName(TEXT("deflect"));
		Choice.Flag = FName(TEXT("t3c_deflected"));
		Choice.Followup = FString(TEXT("Deflected. In S1b, the toast goes on, and nobody asks what the brass cost."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12e"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t3c_told_daughter"));
		Choice.Followup = FString(TEXT("She knows. In S1b, a donor's daughter knows the plaza was bought with a life."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12g"));
		Choice.Tag = FName(TEXT("deflect"));
		Choice.Flag = FName(TEXT("t3d_deflected"));
		Choice.Followup = FString(TEXT("The plaque owes him an answer, and the plaza keeps it."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12g"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t3d_told_son"));
		Choice.Followup = FString(TEXT("The son does not look away. The plaza was bought with a life, and the plaque says so."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12i"));
		Choice.Tag = FName(TEXT("keep_name"));
		Choice.Flag = FName(TEXT("t3e_kept_name"));
		Choice.Followup = FString(TEXT("The name stays on the plaque, and the son tells the city what the plaza cost."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.12i"));
		Choice.Tag = FName(TEXT("rename"));
		Choice.Flag = FName(TEXT("t3e_renamed"));
		Choice.Followup = FString(TEXT("The city renames the plaza, and the plaque keeps the receipt."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.2a"));
		Choice.Tag = FName(TEXT("deflect"));
		Choice.Flag = FName(TEXT("waiter_deflected"));
		Choice.Followup = FString(TEXT("The waiter moves on. You will have to watch the corridor yourself."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.2a"));
		Choice.Tag = FName(TEXT("pump_him"));
		Choice.Flag = FName(TEXT("waiter_schedule"));
		Choice.Followup = FString(TEXT("The waiter gives you the schedule: the service corridor, eleven sharp."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.7b"));
		Choice.Tag = FName(TEXT("fund_research"));
		Choice.Flag = FName(TEXT("t3_fund_research"));
		Choice.Followup = FString(TEXT("The money funds the research. In S1b, the lab remembers where its funding came from."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T3B.7b"));
		Choice.Tag = FName(TEXT("keep_city"));
		Choice.Flag = FName(TEXT("t3_keep_city"));
		Choice.Followup = FString(TEXT("The money buys the city. In S1b, the plaza carries your name in brass."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.4a"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t4_silent_operator"));
		Choice.Followup = FString(TEXT("Silence. In S2a, the crane stands empty \u2014 and nobody knows why."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.4a"));
		Choice.Tag = FName(TEXT("warn_him"));
		Choice.Flag = FName(TEXT("t4_warned_operator"));
		Choice.Followup = FString(TEXT("The operator climbs down. In S2a, a man on that site remembers being warned."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7b"));
		Choice.Tag = FName(TEXT("leave_him"));
		Choice.Flag = FName(TEXT("t4b_left_foreman"));
		Choice.Followup = FString(TEXT("Unpaid. In S2a, the men tell the story of the surveyor who did not pay."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7b"));
		Choice.Tag = FName(TEXT("pay_him"));
		Choice.Flag = FName(TEXT("t4b_paid_foreman"));
		Choice.Followup = FString(TEXT("The men are paid. In S2a, the site remembers a surveyor who paid."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7d"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t4c_silent_operator"));
		Choice.Followup = FString(TEXT("Silence. In S2a, a man waits on an empty site for a line that is gone."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7d"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t4c_told_operator"));
		Choice.Followup = FString(TEXT("He knows. In S2a, a crane operator stops waiting for a train that will never come."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7f"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t4d_silent_son"));
		Choice.Followup = FString(TEXT("The yard stays quiet, and the boy keeps watching for the work to come back."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7f"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t4d_told_son"));
		Choice.Followup = FString(TEXT("The line is gone for good, and the boy asks what his father will do now."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7h"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t4e_silent_daughter"));
		Choice.Followup = FString(TEXT("The yard stays quiet, and the girl keeps watching the gate."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T4B.7h"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t4e_told_daughter"));
		Choice.Followup = FString(TEXT("The line is gone for good, and the girl walks to the yard with her father."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.5a"));
		Choice.Tag = FName(TEXT("leave_it"));
		Choice.Flag = FName(TEXT("t5_left_note"));
		Choice.Followup = FString(TEXT("The note stays on her desk. In S3, she finds it and wonders who read it."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.5a"));
		Choice.Tag = FName(TEXT("take_it"));
		Choice.Flag = FName(TEXT("t5_took_note"));
		Choice.Followup = FString(TEXT("The note, in your pocket. In S3, the judge's words are the only thing that says what she meant."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7b"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t5b_lied_clerk"));
		Choice.Followup = FString(TEXT("She believes the lie. In S3, the blank copy is filed as if it were real."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7b"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t5b_told_clerk"));
		Choice.Followup = FString(TEXT("She knows. In S3, one clerk in the courthouse knows the decree was made, not passed."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7d"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t5c_lied_judge"));
		Choice.Followup = FString(TEXT("She believes the lie. In S3, the decree stands as law, and the judge goes back to her desk."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7d"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t5c_told_judge"));
		Choice.Followup = FString(TEXT("She knows. In S3, a judge writes an injunction against a decree that was made, not passed."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7f"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t5d_lied_daughter"));
		Choice.Followup = FString(TEXT("She nods like she already knows it is not true."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7f"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t5d_told_daughter"));
		Choice.Followup = FString(TEXT("The file is the truth, and the daughter asks what her mother did next."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7h"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t5e_lied_marcher"));
		Choice.Followup = FString(TEXT("She nods like she already knows the decree never lifted."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T5B.7h"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t5e_told_marcher"));
		Choice.Followup = FString(TEXT("The permit is on the docket, and the marcher knows the march worked."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.4b"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t6_silent_neighbour"));
		Choice.Followup = FString(TEXT("Silence. In S3a, a neighbour waits with a pie for people who never arrive."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.4b"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t6_told_neighbour"));
		Choice.Followup = FString(TEXT("The neighbour knows. In S3a, a pie goes back inside, uneaten."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7b"));
		Choice.Tag = FName(TEXT("reassure"));
		Choice.Flag = FName(TEXT("t6b_reassured"));
		Choice.Followup = FString(TEXT("She eats the pie herself. In S3a, a neighbour remembers a kind lie about a family."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7b"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t6b_silent2"));
		Choice.Followup = FString(TEXT("Silence. In S3a, a neighbour waits with a pie for people who never arrive \u2014 twice over."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7d"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t6c_silent_boy"));
		Choice.Followup = FString(TEXT("Silence. In S3a, the house stays a stranger's house, and the boy never hears its story."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7d"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t6c_told_boy"));
		Choice.Followup = FString(TEXT("He knows. In S3a, a boy in Josh's yard knows a family almost lived in his house."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7f"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t6d_silent_grown"));
		Choice.Followup = FString(TEXT("The boy keeps asking the walls."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7f"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t6d_told_grown"));
		Choice.Followup = FString(TEXT("The house remembers the people who lived there, and the boy asks if it remembers him."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7h"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t6e_silent_daughter"));
		Choice.Followup = FString(TEXT("The girl keeps asking the walls."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T6B.7h"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t6e_told_daughter"));
		Choice.Followup = FString(TEXT("The house remembers the people who lived there, and the girl asks if it remembers her."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.5a"));
		Choice.Tag = FName(TEXT("comfort_her"));
		Choice.Flag = FName(TEXT("t7_comforted_aide"));
		Choice.Followup = FString(TEXT("She believes someone saw the deal. In S4, one person in City Hall knows it was real."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.5a"));
		Choice.Tag = FName(TEXT("walk_past"));
		Choice.Flag = FName(TEXT("t7_walked_past"));
		Choice.Followup = FString(TEXT("You walk past. In S4, the aide cries alone \u2014 and the deal is forgotten by everyone but her."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7b"));
		Choice.Tag = FName(TEXT("comfort_again"));
		Choice.Flag = FName(TEXT("t7b_comforted_again"));
		Choice.Followup = FString(TEXT("She believes it again. In S4, one person in City Hall still knows the deal was real."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7b"));
		Choice.Tag = FName(TEXT("walk_past_again"));
		Choice.Flag = FName(TEXT("t7b_walked_again"));
		Choice.Followup = FString(TEXT("You walk past again. In S4, the aide stops asking anyone if it was real."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7d"));
		Choice.Tag = FName(TEXT("say_nothing"));
		Choice.Flag = FName(TEXT("t7c_silent_mayor"));
		Choice.Followup = FString(TEXT("Silence. In S4, the mayor keeps looking for a paper that no longer exists."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7d"));
		Choice.Tag = FName(TEXT("tell_him"));
		Choice.Flag = FName(TEXT("t7c_told_mayor"));
		Choice.Followup = FString(TEXT("He knows. In S4, a mayor knows his deal was burned, and the crackdown was the plan all along."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7f"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t7d_lied_protester"));
		Choice.Followup = FString(TEXT("She smiles like she has heard the lie before."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7f"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t7d_told_protester"));
		Choice.Followup = FString(TEXT("The city paid it anyway, and the protester stays on the plaza."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7h"));
		Choice.Tag = FName(TEXT("lie_to_her"));
		Choice.Flag = FName(TEXT("t7e_lied_aide"));
		Choice.Followup = FString(TEXT("She smiles like she has heard the lie before."));
		Effects.Add(Choice);
	}
	{
		FEchoTrialChoiceEffect Choice;
		Choice.BeatId = FName(TEXT("T7B.7h"));
		Choice.Tag = FName(TEXT("tell_her"));
		Choice.Flag = FName(TEXT("t7e_told_aide"));
		Choice.Followup = FString(TEXT("The deal was never signed, and the aide knows she carried papers for nothing."));
		Effects.Add(Choice);
	}
	return Effects;
}

TArray<FEchoTrialFailState> FEchoTrialsData::BuildFailStates()
{
	TArray<FEchoTrialFailState> States;
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T2B.10c"));
		State.Fail = FString(TEXT("Pick the wrong roof and the second man sees Tyler tying the arsonist up."));
		State.RetryFrom = FName(TEXT("T2B.10c"));
		State.Consequence = FString(TEXT("The second man runs to warn the landlord \u2014 the landlord's next arsonist comes sooner, and the block's memorial will carry a second name."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T2B.10d"));
		State.Fail = FString(TEXT("Seen twice on the rooftops and the second man raises the alarm."));
		State.RetryFrom = FName(TEXT("T2B.10d"));
		State.Consequence = FString(TEXT("The alley is watched when you leave \u2014 Tyler has to carry the arsonist out the front, past the neighbours."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T3B.10a"));
		State.Fail = FString(TEXT("The man in the grey coat keeps you in sight to the third turn."));
		State.RetryFrom = FName(TEXT("T3B.10a"));
		State.Consequence = FString(TEXT("He sees your face and the car's plates \u2014 the councilman's people know a donor was at the garage, and the plaza's cameras know his face a little earlier."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T4B.5b"));
		State.Fail = FString(TEXT("Link the papers wrong and you wait at the wrong crane."));
		State.RetryFrom = FName(TEXT("T4B.5b"));
		State.Consequence = FString(TEXT("The night foreman walks the site and logs a stranger \u2014 the Squad's file on the severed line gets a footnote it should not have."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T4B.5c"));
		State.Fail = FString(TEXT("Seen twice in the floodlights and the foreman calls the site office."));
		State.RetryFrom = FName(TEXT("T4B.5c"));
		State.Consequence = FString(TEXT("The survey is locked in the safe \u2014 Unit 14 files the report from memory instead, and the condemnation reads thinner."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T5B.5b"));
		State.Fail = FString(TEXT("Pick the wrong seal and the filing clerk rejects the decree."));
		State.RetryFrom = FName(TEXT("T5B.5b"));
		State.Consequence = FString(TEXT("The decree files a day late \u2014 the first checkpoint goes up a day late, and the march gets one more night."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T6B.5b"));
		State.Fail = FString(TEXT("The father sees you at his door before the car turns in."));
		State.RetryFrom = FName(TEXT("T6B.5b"));
		State.Consequence = FString(TEXT("The family remembers a man at the door \u2014 Josh's mom will one day describe him to a stranger, and the description will be right."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	{
		FEchoTrialFailState State;
		State.BeatId = FName(TEXT("T7B.5b"));
		State.Fail = FString(TEXT("Pick the wrong list and you burn last week's names."));
		State.RetryFrom = FName(TEXT("T7B.5b"));
		State.Consequence = FString(TEXT("The aide's name is on the list you left behind \u2014 she will be at the plaza when the Guard moves in."));
		State.HeadacheCost = 5.0f;
		States.Add(State);
	}
	return States;
}
