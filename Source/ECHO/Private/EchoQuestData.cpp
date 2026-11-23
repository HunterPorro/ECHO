// Quest data for ECHO (Unreal 5.8).
//
// GENERATED FILE - do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_quest_data.py
// Mirrors the Python directors: 97 quests, 634 quest beats
// (quests.py QUESTS + quest_beats.py BEATS +
// historic_beats.py BEATS + hub_economy.py PAYOUTS).

#include "EchoQuestData.h"

const TMap<FName, FEchoQuestSpec>& FEchoQuestData::GetQuests()
{
	static TMap<FName, FEchoQuestSpec> Quests = BuildQuests();
	return Quests;
}

const TArray<FName>& FEchoQuestData::GetQuestOrder()
{
	static const TArray<FName> Order = {
		FName(TEXT("Q_LAB_COURIER")),
		FName(TEXT("Q_LAB_MEDIC")),
		FName(TEXT("Q_LAB_POWER")),
		FName(TEXT("Q_LAB_GHOST")),
		FName(TEXT("Q_FAR_POSTERS")),
		FName(TEXT("Q_FAR_RADIO")),
		FName(TEXT("Q_FAR_CONVOY")),
		FName(TEXT("Q_FAR_WALL")),
		FName(TEXT("Q_WORLD_ECHO")),
		FName(TEXT("Q_HUB_TWODADS")),
		FName(TEXT("Q_HUB_SURVIVORS")),
		FName(TEXT("Q_HUB_RECRUIT")),
		FName(TEXT("Q_HUB_RESCUE")),
		FName(TEXT("Q_S0_TIPLINE")),
		FName(TEXT("Q_S0_WITMORE")),
		FName(TEXT("Q_S0_INVESTOR")),
		FName(TEXT("Q_S1A_FAMILIES")),
		FName(TEXT("Q_S1B_CAMERAS")),
		FName(TEXT("Q_S2A_LASTTRAIN")),
		FName(TEXT("Q_S3A_PIECES")),
		FName(TEXT("Q_S2_SCAVENGE")),
		FName(TEXT("Q_S3_CARAVAN")),
		FName(TEXT("Q_S3_CHECKPOINT")),
		FName(TEXT("Q_LAB_HARBOR")),
		FName(TEXT("Q_LAB_CAMPUS")),
		FName(TEXT("Q_LAB_SEWER")),
		FName(TEXT("Q_WORLD_ECHO2")),
		FName(TEXT("Q_S0_GALA")),
		FName(TEXT("Q_S1_FERRY")),
		FName(TEXT("Q_S2_SHELTER")),
		FName(TEXT("Q_S3_PRINT")),
		FName(TEXT("Q_S4_WINDOW")),
		FName(TEXT("Q_S5_LIBRARY")),
		FName(TEXT("Q_S0_BANNERS")),
		FName(TEXT("Q_S1_MARKET")),
		FName(TEXT("Q_S2_BRIDGE")),
		FName(TEXT("Q_S3_WIRE")),
		FName(TEXT("Q_S4_SHOP")),
		FName(TEXT("Q_S5_ARCHIVE")),
		FName(TEXT("Q_S0_FLOWERS")),
		FName(TEXT("Q_S1_PHOTOS")),
		FName(TEXT("Q_S2_DOCTOR")),
		FName(TEXT("Q_S3_BAKER")),
		FName(TEXT("Q_S4_GARDENER")),
		FName(TEXT("Q_S5_CLOCK")),
		FName(TEXT("Q_S0_POSTMAN")),
		FName(TEXT("Q_S1_SEAMSTRESS")),
		FName(TEXT("Q_S2_LIGHTHOUSE")),
		FName(TEXT("Q_S3_RUNNER")),
		FName(TEXT("Q_S4_BOOKSELLER")),
		FName(TEXT("Q_S5_BEEKEEPER")),
		FName(TEXT("Q_S0_UNDERTAKER")),
		FName(TEXT("Q_S1A_CLOCKMAKER")),
		FName(TEXT("Q_S2_CAPTAIN")),
		FName(TEXT("Q_S3_APPRENTICE")),
		FName(TEXT("Q_S4_ICEHOUSE")),
		FName(TEXT("Q_S5_DAUGHTER")),
		FName(TEXT("Q_HIST_CHINA")),
		FName(TEXT("Q_HIST_FLORENCE")),
		FName(TEXT("Q_HIST_KYOTO")),
		FName(TEXT("Q_HIST_EGYPT")),
		FName(TEXT("Q_HIST_SYRACUSE")),
		FName(TEXT("Q_HIST_ALEXANDRIA")),
		FName(TEXT("Q_HIST_FLORENCE1503")),
		FName(TEXT("Q_HIST_LONDON")),
		FName(TEXT("Q_HIST_PARIS")),
		FName(TEXT("Q_HIST_CAMBRIDGE")),
		FName(TEXT("Q_HIST_MAINZ")),
		FName(TEXT("Q_HIST_ROME")),
		FName(TEXT("Q_HIST_SCUTARI")),
		FName(TEXT("Q_HIST_MONTGOMERY")),
		FName(TEXT("Q_HIST_LANGLEY")),
		FName(TEXT("Q_HIST_PRAGUE")),
		FName(TEXT("Q_HIST_LYME")),
		FName(TEXT("Q_HIST_DOWNE")),
		FName(TEXT("Q_HIST_CAMBRIDGE1687")),
		FName(TEXT("Q_HIST_COMBAHEE")),
		FName(TEXT("Q_HIST_FROMBORK")),
		FName(TEXT("Q_HIST_BRNO")),
		FName(TEXT("Q_HIST_PARIS1885")),
		FName(TEXT("Q_HIST_GOMBE")),
		FName(TEXT("Q_HIST_SILVERSPRING")),
		FName(TEXT("Q_HIST_ALEXANDRIA300")),
		FName(TEXT("Q_HIST_CROTON")),
		FName(TEXT("Q_HIST_LONDON1928")),
		FName(TEXT("Q_HIST_PITTSBURGH")),
		FName(TEXT("Q_HIST_LONDON1953")),
		FName(TEXT("Q_HIST_BOSTON1876")),
		FName(TEXT("Q_HIST_MENLOPARK1879")),
		FName(TEXT("Q_HIST_KITTYHAWK1903")),
		FName(TEXT("Q_HIST_HARBOURGRACE1932")),
		FName(TEXT("Q_HIST_MOON1969")),
		FName(TEXT("Q_HIST_NEWYORK1888")),
		FName(TEXT("Q_HIST_LONDON1837")),
		FName(TEXT("Q_HIST_PHILADELPHIA1952")),
		FName(TEXT("Q_HIST_PARIS1829")),
		FName(TEXT("Q_HIST_CANAVERAL1983")),
	};
	return Order;
}

const FEchoQuestSpec* FEchoQuestData::FindQuest(FName QuestId)
{
	return GetQuests().Find(QuestId);
}

const FEchoQuestSpec* FEchoQuestData::FindQuestForBeat(FName BeatId)
{
	for (const TPair<FName, FEchoQuestSpec>& Pair : GetQuests())
	{
		for (const FEchoQuestStageBeat& Stage : Pair.Value.StageBeats)
		{
			if (Stage.BeatId == BeatId)
			{
				return &Pair.Value;
			}
		}
	}
	return nullptr;
}

TMap<FName, FEchoQuestSpec> FEchoQuestData::BuildQuests()
{
	TMap<FName, FEchoQuestSpec> Quests;
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_COURIER"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Courier"));
		Quest.Giver = FString(TEXT("FAR contact, Riverside"));
		Quest.Summary = FString(TEXT("A Rivers courier runs samples between the Riverside lab and HQ. Follow him, photograph the lab door, get out."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.AvailableIn.Add(FName(TEXT("S1b")));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.Objectives.Add(FString(TEXT("Follow the courier from the bodega (do not be seen)")));
		Quest.Objectives.Add(FString(TEXT("Photograph the lab door")));
		Quest.Objectives.Add(FString(TEXT("Get the photos to the FAR contact")));
		Quest.Reward = FString(TEXT("FAR trust +1, lab location unlocked (Q_LAB_MEDIC)"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S2a - the courier route no longer exists."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B1"));
			Stage.Objective = FString(TEXT("Follow the courier from the bodega. Do not be seen."));
			Stage.Mechanic = FString(TEXT("follow (checklist): reach each waypoint the courier passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B2"));
			Stage.Objective = FString(TEXT("Photograph the lab door."));
			Stage.Mechanic = FString(TEXT("hold (2 s): frame the door, hold still"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B3"));
			Stage.Objective = FString(TEXT("Get the photos to the FAR contact."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the courier's replacement passes the door."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the courier's replacement passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B5"));
			Stage.Objective = FString(TEXT("Talk to the doorman who saw the flash."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_COURIER.B6"));
			Stage.Objective = FString(TEXT("Report the route to the FAR contact."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_MEDIC"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Medic"));
		Quest.Giver = FString(TEXT("FAR contact, Riverside"));
		Quest.Summary = FString(TEXT("The Riverside lab tests on people. A medic inside wants out - and she has the trial records."));
		Quest.AvailableIn.Add(FName(TEXT("S1b")));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Reach the lab service entrance at night")));
		Quest.Objectives.Add(FString(TEXT("Escort the medic out (stealth, no alarms)")));
		Quest.Objectives.Add(FString(TEXT("Deliver the trial records to the FAR")));
		Quest.Reward = FString(TEXT("FAR trust +1, the lab's trial records (story)"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - the lab is walled off."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B1"));
			Stage.Objective = FString(TEXT("Reach the lab service entrance at night."));
			Stage.Mechanic = FString(TEXT("stealth: hold (3 s) at the door, no alarms"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B2"));
			Stage.Objective = FString(TEXT("Escort the medic out. No alarms."));
			Stage.Mechanic = FString(TEXT("escort (checklist): she follows you \u2014 reach each waypoint"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B3"));
			Stage.Objective = FString(TEXT("Deliver the trial records to the FAR."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B4"));
			Stage.Objective = FString(TEXT("Hold still while the night nurse walks the ward."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the night nurse passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B5"));
			Stage.Objective = FString(TEXT("Talk to the nurse who let the medic out."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_MEDIC.B6"));
			Stage.Objective = FString(TEXT("Report the ward and the records to the FAR contact."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_POWER"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("Cut the Power"));
		Quest.Giver = FString(TEXT("FAR contact, Downtown"));
		Quest.Summary = FString(TEXT("The Downtown lab runs on a substation under the plaza. Cut it, and the lab goes dark for one night - long enough to raid it."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.Objectives.Add(FString(TEXT("Reach the substation (rooftops, no street route)")));
		Quest.Objectives.Add(FString(TEXT("Cut the power (timed, 60 s before the backup kicks in)")));
		Quest.Objectives.Add(FString(TEXT("Raid the lab while it is dark")));
		Quest.Reward = FString(TEXT("FAR trust +1, lab raided (story), the Downtown lab is gone"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S4 - the lab is a ruin anyway."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B1"));
			Stage.Objective = FString(TEXT("Reach the substation. Rooftops \u2014 no street route."));
			Stage.Mechanic = FString(TEXT("climb: reach the roof trigger"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B2"));
			Stage.Objective = FString(TEXT("Cut the power. Sixty seconds before the backup kicks in."));
			Stage.Mechanic = FString(TEXT("hold (10 s): the cut, while the backup counts down"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B3"));
			Stage.Objective = FString(TEXT("Raid the lab while it is dark."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B4"));
			Stage.Objective = FString(TEXT("Hold the cut while the backup counts down."));
			Stage.Mechanic = FString(TEXT("hold (10 s): the backup is counting down"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B5"));
			Stage.Objective = FString(TEXT("Take the trial data from the server room."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_POWER.B6"));
			Stage.Objective = FString(TEXT("Get out, and report back to the FAR contact."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_GHOST"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Ghost Lab"));
		Quest.Giver = FString(TEXT("Witmore, Harvard"));
		Quest.Summary = FString(TEXT("Witmore heard of a lab that is not on any map - a lab that only exists in one version of the timeline. Find the seam."));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Find the seam (Timeline Sight, in the alley behind the bodega)")));
		Quest.Objectives.Add(FString(TEXT("Step through - the lab is there, and it is not")));
		Quest.Objectives.Add(FString(TEXT("Take the prototype, leave no trace")));
		Quest.Reward = FString(TEXT("FAR trust +1, the prototype (story), Witmore's trust"));
		Quest.ExpiresNote = FString(TEXT("Never erased - it exists outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B1"));
			Stage.Objective = FString(TEXT("Find the seam. Timeline Sight, in the alley behind the bodega."));
			Stage.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B2"));
			Stage.Objective = FString(TEXT("Step through. The lab is there, and it is not."));
			Stage.Mechanic = FString(TEXT("shift: the seam opens; you are teleported to the ghost lab"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B3"));
			Stage.Objective = FString(TEXT("Take the prototype. Leave no trace."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B4"));
			Stage.Objective = FString(TEXT("Get out the way you came in."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B5"));
			Stage.Objective = FString(TEXT("Witmore is on the line. Tell him what the prototype is."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_GHOST.B6"));
			Stage.Objective = FString(TEXT("Hold the seam open while you step out."));
			Stage.Mechanic = FString(TEXT("hold (5 s): the seam is closing"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_FAR_POSTERS"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("Paper Walls"));
		Quest.Giver = FString(TEXT("FAR printer, Riverside basement"));
		Quest.Summary = FString(TEXT("Before the wall goes up, the FAR needs the city to see. Put up posters at five spots, and do not get caught."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Collect the posters from the basement")));
		Quest.Objectives.Add(FString(TEXT("Put up 5 posters (Downtown, Riverside, Harbor)")));
		Quest.Objectives.Add(FString(TEXT("Meet the printer back at the basement")));
		Quest.Reward = FString(TEXT("FAR trust +1, the protest crowd at the wall (S3) is bigger"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1b - the wall goes up and the posters come down."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B1"));
			Stage.Objective = FString(TEXT("Collect the posters from the basement."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B2"));
			Stage.Objective = FString(TEXT("Put up 5 posters (Downtown, Riverside, Harbor)."));
			Stage.Mechanic = FString(TEXT("checklist: one poster per spot"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B3"));
			Stage.Objective = FString(TEXT("Meet the printer back at the basement."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B4"));
			Stage.Objective = FString(TEXT("Stand at the plaza poster while the patrol passes."));
			Stage.Mechanic = FString(TEXT("hold (5 s): stand at the plaza poster while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B5"));
			Stage.Objective = FString(TEXT("Talk to the printer's boy in the basement."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_POSTERS.B6"));
			Stage.Objective = FString(TEXT("Check the bodega wall poster \u2014 the one that stayed up."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_FAR_RADIO"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Radio"));
		Quest.Giver = FString(TEXT("FAR operator, S3a safe house"));
		Quest.Summary = FString(TEXT("The Death Squad jams the FAR radio. Find the jammer on the roof of the wall, and the city hears the truth for one hour."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Climb the wall (rooftops, at night)")));
		Quest.Objectives.Add(FString(TEXT("Disable the jammer (hold, 10 s, while the patrol passes)")));
		Quest.Objectives.Add(FString(TEXT("Broadcast for 60 s")));
		Quest.Reward = FString(TEXT("FAR trust +2, the city hears the FAR (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B1"));
			Stage.Objective = FString(TEXT("Climb the wall. Rooftops, at night."));
			Stage.Mechanic = FString(TEXT("climb: reach the roof trigger"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B2"));
			Stage.Objective = FString(TEXT("Disable the jammer. Hold, while the patrol passes."));
			Stage.Mechanic = FString(TEXT("hold (10 s)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B3"));
			Stage.Objective = FString(TEXT("Broadcast for 60 s."));
			Stage.Mechanic = FString(TEXT("hold (10 s, standing in for the 60 s broadcast)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B4"));
			Stage.Objective = FString(TEXT("Broadcast live for the city. Sixty seconds."));
			Stage.Mechanic = FString(TEXT("hold (10 s, standing in for the 60 s broadcast)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B5"));
			Stage.Objective = FString(TEXT("The patrol is on the roof. Do not be seen."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_RADIO.B6"));
			Stage.Objective = FString(TEXT("Get the broadcast tape to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_FAR_CONVOY"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Convoy"));
		Quest.Giver = FString(TEXT("FAR commander, S3a safe house"));
		Quest.Summary = FString(TEXT("A Death Squad convoy runs supplies through Riverside every night. Ambush it - or let it pass and live to fight another day. This is the convoy from Hunter's mockup."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Scout the convoy route (3 checkpoints)")));
		Quest.Objectives.Add(FString(TEXT("Choose: ambush, or sabotage the road and walk away")));
		Quest.Objectives.Add(FString(TEXT("Get the supplies (or the intel) to the safe house")));
		Quest.Reward = FString(TEXT("FAR trust +2, convoy supplies (gear) or convoy intel (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B1"));
			Stage.Objective = FString(TEXT("Scout the convoy route. Three checkpoints."));
			Stage.Mechanic = FString(TEXT("checklist: reach all three checkpoints"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B2"));
			Stage.Objective = FString(TEXT("Choose: ambush, or sabotage the road and walk away."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B3"));
			Stage.Objective = FString(TEXT("Get the supplies (or the intel) to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B4"));
			Stage.Objective = FString(TEXT("Watch the road one more night. Make sure the Squad did not change the route."));
			Stage.Mechanic = FString(TEXT("hold (10 s): watch the road"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B5"));
			Stage.Objective = FString(TEXT("Take the convoy manifest."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_CONVOY.B6"));
			Stage.Objective = FString(TEXT("Report the road and the manifest to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_FAR_WALL"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Wall"));
		Quest.Giver = FString(TEXT("FAR commander, S3a safe house"));
		Quest.Summary = FString(TEXT("The protest at the Rivers Industries wall. The crowd is unarmed. The Death Squad is on the wall. Keep the crowd alive."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Reach the protest (through the checkpoint, without a fight)")));
		Quest.Objectives.Add(FString(TEXT("Hold the line - keep the crowd from charging the wall")));
		Quest.Objectives.Add(FString(TEXT("Get the injured out when the Squad opens fire")));
		Quest.Reward = FString(TEXT("FAR trust +2, the protest survives (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B1"));
			Stage.Objective = FString(TEXT("Reach the protest. Through the checkpoint, without a fight."));
			Stage.Mechanic = FString(TEXT("walk (the checkpoint watches)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B2"));
			Stage.Objective = FString(TEXT("Hold the line. Keep the crowd from charging the wall."));
			Stage.Mechanic = FString(TEXT("hold (10 s): stand with the crowd"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B3"));
			Stage.Objective = FString(TEXT("Get the injured out when the Squad opens fire."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B4"));
			Stage.Objective = FString(TEXT("Reach the two medics in the crowd."));
			Stage.Mechanic = FString(TEXT("checklist: reach both medics"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B5"));
			Stage.Objective = FString(TEXT("Take the megaphone. Speak to the crowd."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_FAR_WALL.B6"));
			Stage.Objective = FString(TEXT("Hold the line until the Squad pulls back."));
			Stage.Mechanic = FString(TEXT("hold (10 s): stand with the crowd"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_WORLD_ECHO"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Echoes"));
		Quest.Giver = FString(TEXT("None - found in the world"));
		Quest.Summary = FString(TEXT("Timeline Sight shows you echoes - moments from the other timeline, frozen in place. Find them. Each one is a piece of the story."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.AvailableIn.Add(FName(TEXT("S1b")));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Find 10 echoes across Lakemont (Timeline Sight)")));
		Quest.Reward = FString(TEXT("Story. Each echo is a scene from the timeline that was."));
		Quest.ExpiresNote = FString(TEXT("Never erased."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_WORLD_ECHO.B1"));
			Stage.Objective = FString(TEXT("Find 10 echoes across Lakemont (Timeline Sight)."));
			Stage.Mechanic = FString(TEXT("checklist: one echo per spot (Timeline Sight shows it on entry)"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HUB_TWODADS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Two Dads"));
		Quest.Giver = FString(TEXT("Josh's dad, the bodega (S1)"));
		Quest.Summary = FString(TEXT("In S1 your dad is alive again - the bodega is open, and he does not know you. Spend an afternoon with him before the timeline takes him back."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Sit with Dad at the counter")));
		Quest.Objectives.Add(FString(TEXT("Help him restock two shelves")));
		Quest.Objectives.Add(FString(TEXT("Take a photo together at the door")));
		Quest.Reward = FString(TEXT("Story. A photo of two dads - the one who raised you, and the one you saved."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1b - the bodega becomes a Rivers storefront."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_TWODADS.B1"));
			Stage.Objective = FString(TEXT("Sit with Dad at the counter."));
			Stage.Mechanic = FString(TEXT("hold (3 s): sit with Dad"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_TWODADS.B2"));
			Stage.Objective = FString(TEXT("Help him restock two shelves."));
			Stage.Mechanic = FString(TEXT("checklist: restock 2 shelves"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_TWODADS.B3"));
			Stage.Objective = FString(TEXT("Take a photo together at the door."));
			Stage.Mechanic = FString(TEXT("hold (2 s): the photo"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HUB_SURVIVORS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Survivors"));
		Quest.Giver = FString(TEXT("FAR contact, Riverside basement"));
		Quest.Summary = FString(TEXT("After the Fracture, people are hiding in the ruins. Find three survivors, and learn what happened to Dylan's parents."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Find 3 survivors in the ruins")));
		Quest.Objectives.Add(FString(TEXT("Ask about Dylan's parents")));
		Quest.Objectives.Add(FString(TEXT("Bring supplies back to the basement")));
		Quest.Reward = FString(TEXT("Story. Dylan's parents, and the names of the living."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - martial law empties the ruins."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_SURVIVORS.B1"));
			Stage.Objective = FString(TEXT("Find 3 survivors in the ruins."));
			Stage.Mechanic = FString(TEXT("checklist: find 3 survivors"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_SURVIVORS.B2"));
			Stage.Objective = FString(TEXT("Ask about Dylan's parents."));
			Stage.Mechanic = FString(TEXT("dialogue: ask about Dylan's parents"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_SURVIVORS.B3"));
			Stage.Objective = FString(TEXT("Bring supplies back to the basement."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HUB_RECRUIT"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("Recruit the March"));
		Quest.Giver = FString(TEXT("FAR commander, Riverside basement"));
		Quest.Summary = FString(TEXT("The protest needs bodies. Recruit three marchers from the streets, give the speech, and meet at the wall."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Recruit 3 marchers")));
		Quest.Objectives.Add(FString(TEXT("Give the speech at the plaza")));
		Quest.Objectives.Add(FString(TEXT("Meet the crowd at the wall")));
		Quest.Reward = FString(TEXT("FAR trust +1, the protest crowd at the wall (S3) is bigger"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S4 - lockdown ends the march."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B1"));
			Stage.Objective = FString(TEXT("Recruit 3 marchers from the streets."));
			Stage.Mechanic = FString(TEXT("checklist: recruit 3 marchers"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B2"));
			Stage.Objective = FString(TEXT("Give the speech at the plaza."));
			Stage.Mechanic = FString(TEXT("dialogue: the speech"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B3"));
			Stage.Objective = FString(TEXT("Meet the crowd at the wall."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B4"));
			Stage.Objective = FString(TEXT("Recruit 2 more marchers from the streets."));
			Stage.Mechanic = FString(TEXT("checklist: recruit 2 more marchers"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B5"));
			Stage.Objective = FString(TEXT("Talk to the FAR commander at the wall."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RECRUIT.B6"));
			Stage.Objective = FString(TEXT("Hold the line while the march moves off."));
			Stage.Mechanic = FString(TEXT("hold (5 s): the march moves off"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HUB_RESCUE"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Boxed-In"));
		Quest.Giver = FString(TEXT("FAR leader, Riverside basement"));
		Quest.Summary = FString(TEXT("Protesters are boxed in by the Death Squad at the plaza. Get them out - two at a time, quiet - and hold the line."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the boxed-in protesters")));
		Quest.Objectives.Add(FString(TEXT("Get 2 injured protesters out")));
		Quest.Objectives.Add(FString(TEXT("Hold the line at the plaza")));
		Quest.Reward = FString(TEXT("FAR trust +1, the rescue is remembered in S5"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S5 - the rescue is over, and the city remembers it."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B1"));
			Stage.Objective = FString(TEXT("Reach the boxed-in protesters at the plaza."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B2"));
			Stage.Objective = FString(TEXT("Get 2 injured protesters out."));
			Stage.Mechanic = FString(TEXT("checklist: get 2 injured protesters out"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B3"));
			Stage.Objective = FString(TEXT("Hold the line at the plaza."));
			Stage.Mechanic = FString(TEXT("hold (5 s): hold the line"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B4"));
			Stage.Objective = FString(TEXT("Get 2 more injured protesters out."));
			Stage.Mechanic = FString(TEXT("checklist: get 2 more injured protesters out"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B5"));
			Stage.Objective = FString(TEXT("Talk to the FAR medic at the plaza."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_HUB_RESCUE.B6"));
			Stage.Objective = FString(TEXT("Hold the line while the last of them get clear."));
			Stage.Mechanic = FString(TEXT("hold (5 s): hold the line"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_TIPLINE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Tip Line"));
		Quest.Giver = FString(TEXT("News 11 tip line"));
		Quest.Summary = FString(TEXT("News 11 is asking for tips on the Isabella case. Someone called in - a voice that saw the car. Follow it up."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Call the tip line from the payphone")));
		Quest.Objectives.Add(FString(TEXT("Meet the caller at the pier, check the alley")));
		Quest.Objectives.Add(FString(TEXT("Give the tip to the detective")));
		Quest.Reward = FString(TEXT("Story. The tip line, and the car nobody reported."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1 - the case goes cold in the new timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_TIPLINE.B1"));
			Stage.Objective = FString(TEXT("Call the tip line from the payphone."));
			Stage.Mechanic = FString(TEXT("dialogue: call the tip line"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_TIPLINE.B2"));
			Stage.Objective = FString(TEXT("Meet the caller at the pier. Check the alley payphone."));
			Stage.Mechanic = FString(TEXT("checklist: the pier, then the alley"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_TIPLINE.B3"));
			Stage.Objective = FString(TEXT("Give the tip to the detective."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_WITMORE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Witmore's Errands"));
		Quest.Giver = FString(TEXT("Professor Witmore, Harvard"));
		Quest.Summary = FString(TEXT("Witmore needs his papers before Rivers comes to Harvard - three sets, scattered across Lakemont, and a phone call to close it out."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Collect Witmore's 3 sets of papers")));
		Quest.Objectives.Add(FString(TEXT("Deliver them to the Harvard courier")));
		Quest.Objectives.Add(FString(TEXT("Call Witmore")));
		Quest.Reward = FString(TEXT("Story. Witmore's trust, before the theory is even spoken."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1 - Harvard forgets the errand."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_WITMORE.B1"));
			Stage.Objective = FString(TEXT("Collect Witmore's 3 sets of papers."));
			Stage.Mechanic = FString(TEXT("checklist: 3 sets of papers"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_WITMORE.B2"));
			Stage.Objective = FString(TEXT("Deliver them to the Harvard courier."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_WITMORE.B3"));
			Stage.Objective = FString(TEXT("Call Witmore."));
			Stage.Mechanic = FString(TEXT("dialogue: call Witmore"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_INVESTOR"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Investor Favors"));
		Quest.Giver = FString(TEXT("Rivers Industries board"));
		Quest.Summary = FString(TEXT("Three million orders in an hour, and the investors want in. Two of them want a word with Rivers before the board meeting."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Meet 2 investors (Downtown, the plaza)")));
		Quest.Objectives.Add(FString(TEXT("Call the investor who will not wait")));
		Quest.Objectives.Add(FString(TEXT("Attend the board meeting")));
		Quest.Reward = FString(TEXT("Story. The Echo launch, from the money's side."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1 - the board meeting never happens."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_INVESTOR.B1"));
			Stage.Objective = FString(TEXT("Meet 2 investors (Downtown, the plaza)."));
			Stage.Mechanic = FString(TEXT("checklist: 2 investors"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_INVESTOR.B2"));
			Stage.Objective = FString(TEXT("Call the investor who will not wait."));
			Stage.Mechanic = FString(TEXT("dialogue: call the investor"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_INVESTOR.B3"));
			Stage.Objective = FString(TEXT("Attend the board meeting."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1A_FAMILIES"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Saved Block"));
		Quest.Giver = FString(TEXT("The saved block, Riverside"));
		Quest.Summary = FString(TEXT("The 1978 block lives again, and its families are new to Lakemont. Meet three of them - and hear what the fire took, and what it gave back."));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Meet 3 families on the saved block")));
		Quest.Objectives.Add(FString(TEXT("Listen to the family's story")));
		Quest.Objectives.Add(FString(TEXT("Take a photo at the block")));
		Quest.Reward = FString(TEXT("Story. The families Trial 2 saved, and the community center that never existed."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1b - the block becomes a Rivers storefront."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_FAMILIES.B1"));
			Stage.Objective = FString(TEXT("Meet 3 families on the saved block."));
			Stage.Mechanic = FString(TEXT("checklist: 3 families"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_FAMILIES.B2"));
			Stage.Objective = FString(TEXT("Listen to the family's story."));
			Stage.Mechanic = FString(TEXT("dialogue: listen"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_FAMILIES.B3"));
			Stage.Objective = FString(TEXT("Take a photo at the block."));
			Stage.Mechanic = FString(TEXT("hold (2 s): the photo"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1B_CAMERAS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Cameras"));
		Quest.Giver = FString(TEXT("FAR contact, Downtown"));
		Quest.Summary = FString(TEXT("Surveillance cameras are on every corner of the new Midtown. Somebody is watching. Find out who - photograph the cameras, trace the feed."));
		Quest.AvailableIn.Add(FName(TEXT("S1b")));
		Quest.Objectives.Add(FString(TEXT("Photograph 3 cameras")));
		Quest.Objectives.Add(FString(TEXT("Trace the feed (Timeline Sight)")));
		Quest.Objectives.Add(FString(TEXT("Report back to the FAR contact")));
		Quest.Reward = FString(TEXT("Story. Who watches Rivers' City."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S2 - the cameras are the least of it then."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1B_CAMERAS.B1"));
			Stage.Objective = FString(TEXT("Photograph 3 cameras."));
			Stage.Mechanic = FString(TEXT("checklist: 3 cameras"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1B_CAMERAS.B2"));
			Stage.Objective = FString(TEXT("Trace the feed (Timeline Sight)."));
			Stage.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1B_CAMERAS.B3"));
			Stage.Objective = FString(TEXT("Report back to the FAR contact."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2A_LASTTRAIN"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Last Train"));
		Quest.Giver = FString(TEXT("FAR contact, the Elevated"));
		Quest.Summary = FString(TEXT("The Elevated is being erased. The last civilians are still on the platform. Get them off before the line goes."));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Reach the platform")));
		Quest.Objectives.Add(FString(TEXT("Get 2 civilians off the platform")));
		Quest.Objectives.Add(FString(TEXT("Hold the train until they are clear")));
		Quest.Reward = FString(TEXT("Story. The last train out of the Severed Line."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - the line is gone, and so are they."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2A_LASTTRAIN.B1"));
			Stage.Objective = FString(TEXT("Reach the platform."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2A_LASTTRAIN.B2"));
			Stage.Objective = FString(TEXT("Get 2 civilians off the platform."));
			Stage.Mechanic = FString(TEXT("checklist: 2 civilians"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2A_LASTTRAIN.B3"));
			Stage.Objective = FString(TEXT("Hold the train until they are clear."));
			Stage.Mechanic = FString(TEXT("hold (5 s): hold the train"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3A_PIECES"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Pieces of Home"));
		Quest.Giver = FString(TEXT("None - found in the world"));
		Quest.Summary = FString(TEXT("Josh's old life is fading - his house, his street, his room belong to someone else now. Recover three pieces of it before they fade."));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Find 3 pieces of your old life (Timeline Sight)")));
		Quest.Objectives.Add(FString(TEXT("Keep the one that matters")));
		Quest.Objectives.Add(FString(TEXT("Bring it home")));
		Quest.Reward = FString(TEXT("Story. Three pieces of a life that no longer exists."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S4 - the pieces fade with the state."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3A_PIECES.B1"));
			Stage.Objective = FString(TEXT("Find 3 pieces of your old life (Timeline Sight)."));
			Stage.Mechanic = FString(TEXT("checklist: 3 pieces (Timeline Sight shows each on entry)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3A_PIECES.B2"));
			Stage.Objective = FString(TEXT("Keep the one that matters."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3A_PIECES.B3"));
			Stage.Objective = FString(TEXT("Bring it home."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_SCAVENGE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Scavenge Run"));
		Quest.Giver = FString(TEXT("Charlie's friend, the sewer guide"));
		Quest.Summary = FString(TEXT("The ruins have supplies, if you know where to look. The sewer guide knows. Scavenge three caches with him, and bring them back."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Meet the guide in the ruins")));
		Quest.Objectives.Add(FString(TEXT("Scavenge 3 supply caches")));
		Quest.Objectives.Add(FString(TEXT("Deliver the supplies to the basement")));
		Quest.Reward = FString(TEXT("Story. The guide, and what the ruins still hold."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - martial law empties the ruins."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SCAVENGE.B1"));
			Stage.Objective = FString(TEXT("Meet the guide in the ruins."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SCAVENGE.B2"));
			Stage.Objective = FString(TEXT("Scavenge 3 supply caches."));
			Stage.Mechanic = FString(TEXT("checklist: 3 caches"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SCAVENGE.B3"));
			Stage.Objective = FString(TEXT("Deliver the supplies to the basement."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_CARAVAN"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Caravan"));
		Quest.Giver = FString(TEXT("FAR quartermaster, safe house"));
		Quest.Summary = FString(TEXT("A FAR supply caravan runs the south road every night. Intercept it - take the supplies, or let it pass and live to fight another day."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Scout the caravan route (3 checkpoints)")));
		Quest.Objectives.Add(FString(TEXT("Choose: take the supplies, or let it pass")));
		Quest.Objectives.Add(FString(TEXT("Get the supplies (or the word) to the safe house")));
		Quest.Reward = FString(TEXT("FAR trust +1, caravan supplies (gear) or the caravan's silence (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B1"));
			Stage.Objective = FString(TEXT("Scout the caravan route. Three checkpoints."));
			Stage.Mechanic = FString(TEXT("checklist: reach all three checkpoints"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B2"));
			Stage.Objective = FString(TEXT("Choose: take the supplies, or let it pass."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B3"));
			Stage.Objective = FString(TEXT("Get the supplies (or the word) to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B4"));
			Stage.Objective = FString(TEXT("Watch the road for the second run."));
			Stage.Mechanic = FString(TEXT("hold (10 s): watching the road"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B5"));
			Stage.Objective = FString(TEXT("Talk to the FAR quartermaster at the safe house."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CARAVAN.B6"));
			Stage.Objective = FString(TEXT("Report the second run to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_CHECKPOINT"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("Past the Checkpoint"));
		Quest.Giver = FString(TEXT("FAR contact, Riverside basement"));
		Quest.Summary = FString(TEXT("The checkpoints watch everyone. Get past one - papers, patience, and a quiet walk - and reach the safe house."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Find the papers")));
		Quest.Objectives.Add(FString(TEXT("Pass the checkpoint")));
		Quest.Objectives.Add(FString(TEXT("Reach the safe house")));
		Quest.Reward = FString(TEXT("FAR trust +1, the safe house is reachable"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B1"));
			Stage.Objective = FString(TEXT("Find the papers."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B2"));
			Stage.Objective = FString(TEXT("Pass the checkpoint."));
			Stage.Mechanic = FString(TEXT("hold (5 s): walk through, do not run"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B3"));
			Stage.Objective = FString(TEXT("Reach the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B4"));
			Stage.Objective = FString(TEXT("Look at the checkpoint with Timeline Sight."));
			Stage.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B5"));
			Stage.Objective = FString(TEXT("Talk to the guard on the checkpoint."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_CHECKPOINT.B6"));
			Stage.Objective = FString(TEXT("Reach the safe house with the papers still in hand."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_HARBOR"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Harbor Lab"));
		Quest.Giver = FString(TEXT("FAR contact, Harbor"));
		Quest.Summary = FString(TEXT("A Rivers lab on the pier, quiet since the war. Cut the lock, take the samples, and leave before the patrol comes back."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Reach the pier lab")));
		Quest.Objectives.Add(FString(TEXT("Cut the lock")));
		Quest.Objectives.Add(FString(TEXT("Take the samples")));
		Quest.Reward = FString(TEXT("FAR trust +1, the harbor lab's samples (story)"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S4 - the pier is sealed."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B1"));
			Stage.Objective = FString(TEXT("Reach the pier lab."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B2"));
			Stage.Objective = FString(TEXT("Cut the lock."));
			Stage.Mechanic = FString(TEXT("hold (5 s): cut the lock"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B3"));
			Stage.Objective = FString(TEXT("Take the samples."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B4"));
			Stage.Objective = FString(TEXT("Hold still while the pier patrol passes."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B5"));
			Stage.Objective = FString(TEXT("Talk to the dockworker who saw you."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_HARBOR.B6"));
			Stage.Objective = FString(TEXT("Leave the pier lab behind, in the dark."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_CAMPUS"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Campus Lab"));
		Quest.Giver = FString(TEXT("FAR contact, South District"));
		Quest.Summary = FString(TEXT("The campus lab is sealed, the spiders patrol it, and the records inside name everyone the lab ever tested on. Get them out - then burn them."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the campus gate")));
		Quest.Objectives.Add(FString(TEXT("Take 2 record samples")));
		Quest.Objectives.Add(FString(TEXT("Burn the records")));
		Quest.Reward = FString(TEXT("FAR trust +1, the names are out - then gone"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S5 - the campus becomes Joshua Industries."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B1"));
			Stage.Objective = FString(TEXT("Reach the campus gate."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B2"));
			Stage.Objective = FString(TEXT("Take 2 record samples."));
			Stage.Mechanic = FString(TEXT("checklist: 2 record samples"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B3"));
			Stage.Objective = FString(TEXT("Burn the records."));
			Stage.Mechanic = FString(TEXT("hold (5 s): burn the records"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B4"));
			Stage.Objective = FString(TEXT("Hold still while the spider sweeps the gate."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the spider sweeps"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B5"));
			Stage.Objective = FString(TEXT("Talk to the archivist who kept the records."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_CAMPUS.B6"));
			Stage.Objective = FString(TEXT("Leave the campus lab behind."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_LAB_SEWER"));
		Quest.Chain = FName(TEXT("Side Labs"));
		Quest.Name = FString(TEXT("The Sewer Lab"));
		Quest.Giver = FString(TEXT("FAR contact, Riverside basement"));
		Quest.Summary = FString(TEXT("A Rivers lab under Riverside, down the storm drain: the sewer water hides what it makes. Find the chemist, take a sample, and seal the drain behind you."));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.Objectives.Add(FString(TEXT("Reach the storm drain")));
		Quest.Objectives.Add(FString(TEXT("Find the chemist")));
		Quest.Objectives.Add(FString(TEXT("Take a sample")));
		Quest.Reward = FString(TEXT("FAR trust +1, the sewer lab's sample (story)"));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3a - the drain is sealed."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B1"));
			Stage.Objective = FString(TEXT("Reach the storm drain under Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B2"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes below."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B3"));
			Stage.Objective = FString(TEXT("Talk to the chemist who works the sewer lab."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B4"));
			Stage.Objective = FString(TEXT("Open the 3 valves that feed the lab."));
			Stage.Mechanic = FString(TEXT("checklist: 3 valves"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B5"));
			Stage.Objective = FString(TEXT("Take a sample from the lab bench."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_LAB_SEWER.B6"));
			Stage.Objective = FString(TEXT("Report to the FAR contact and seal the drain."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_WORLD_ECHO2"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("Erased, Again"));
		Quest.Giver = FString(TEXT("None - found in the world"));
		Quest.Summary = FString(TEXT("More echoes - moments from the timelines that were, frozen in place. Six of them, in the city that forgot them."));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Find 6 echoes across Lakemont (Timeline Sight)")));
		Quest.Reward = FString(TEXT("Story. Six more pieces of the timeline that was."));
		Quest.ExpiresNote = FString(TEXT("Never erased."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_WORLD_ECHO2.B1"));
			Stage.Objective = FString(TEXT("Find 6 echoes across Lakemont (Timeline Sight)."));
			Stage.Mechanic = FString(TEXT("checklist: one echo per spot (Timeline Sight shows it on entry)"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_GALA"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("After the Gala"));
		Quest.Giver = FString(TEXT("Rivers Industries press officer, Downtown plaza"));
		Quest.Summary = FString(TEXT("The morning after the unveiling: three million orders, a press conference, and a city that already believes. Take the press's temperature before the night takes it all back."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Reach the plaza the morning after the gala")));
		Quest.Objectives.Add(FString(TEXT("Collect 2 press items (a badge, an order slip)")));
		Quest.Objectives.Add(FString(TEXT("Listen to the press conference replay")));
		Quest.Reward = FString(TEXT("Story. The Echo launch, the morning after."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1 - the gala is a memory by then."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B1"));
			Stage.Objective = FString(TEXT("Reach the plaza the morning after the gala."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B2"));
			Stage.Objective = FString(TEXT("Collect 2 press items: a badge, an order slip."));
			Stage.Mechanic = FString(TEXT("checklist: 2 press items"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B3"));
			Stage.Objective = FString(TEXT("Listen to the press conference replay."));
			Stage.Mechanic = FString(TEXT("hold (5 s): the press conference replay"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B4"));
			Stage.Objective = FString(TEXT("Hold still while the press crowd passes the plaza."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the press crowd passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B5"));
			Stage.Objective = FString(TEXT("Talk to the press officer who ran the gala."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_GALA.B6"));
			Stage.Objective = FString(TEXT("Give the press items to the Ledger reporter."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1_FERRY"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Ferryman's Fare"));
		Quest.Giver = FString(TEXT("The Ferryman, Harbor pier"));
		Quest.Summary = FString(TEXT("The river is the one road the timeline cannot move, and the ferryman charges the same either way. Find his lost coin, pay the fare, and cross before the Squad notices the pier."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Reach the Harbor pier")));
		Quest.Objectives.Add(FString(TEXT("Find the lost coin and the fare token")));
		Quest.Objectives.Add(FString(TEXT("Cross the river")));
		Quest.Reward = FString(TEXT("Story. The river, and the man who counts the tide."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1b - the pier is a Rivers storefront then."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B1"));
			Stage.Objective = FString(TEXT("Reach the Harbor pier."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B2"));
			Stage.Objective = FString(TEXT("Find the lost coin and the fare token."));
			Stage.Mechanic = FString(TEXT("checklist: the lost coin, the fare token"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B3"));
			Stage.Objective = FString(TEXT("Wait for the tide at the pier."));
			Stage.Mechanic = FString(TEXT("hold (5 s): wait for the tide"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B4"));
			Stage.Objective = FString(TEXT("Hold still while the Squad patrol passes the pier."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B5"));
			Stage.Objective = FString(TEXT("Talk to the ferryman who counts the tide."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_FERRY.B6"));
			Stage.Objective = FString(TEXT("Cross the river, and report back to the pier."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_SHELTER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Shelter"));
		Quest.Giver = FString(TEXT("The Chaplain, Harbor shelter"));
		Quest.Summary = FString(TEXT("After the Fracture, the shelter is the only warm room in Lakemont. Bring blankets and medicine, sit with the people who are waiting, and keep the quiet."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Reach the Harbor shelter")));
		Quest.Objectives.Add(FString(TEXT("Scavenge 2 caches (blankets, medicine)")));
		Quest.Objectives.Add(FString(TEXT("Sit with the shelter, and report back")));
		Quest.Reward = FString(TEXT("Story. The shelter, and the chaplain who buries the dead in every timeline."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - martial law empties the shelter."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B1"));
			Stage.Objective = FString(TEXT("Reach the Harbor shelter."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B2"));
			Stage.Objective = FString(TEXT("Scavenge 2 caches: blankets, medicine."));
			Stage.Mechanic = FString(TEXT("checklist: blankets, medicine"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B3"));
			Stage.Objective = FString(TEXT("Sit with the shelter for a while."));
			Stage.Mechanic = FString(TEXT("hold (5 s): sit with the shelter"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes the shelter."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B5"));
			Stage.Objective = FString(TEXT("Talk to the chaplain who runs the shelter."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_SHELTER.B6"));
			Stage.Objective = FString(TEXT("Report back to the shelter door."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_PRINT"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Underground Press"));
		Quest.Giver = FString(TEXT("FAR printer, Riverside basement"));
		Quest.Summary = FString(TEXT("The Squad jams the radio and burns the posters. The press is what is left. Ink, paper, and one hour while the checkpoint sweep passes."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Reach the basement press")));
		Quest.Objectives.Add(FString(TEXT("Collect ink and paper")));
		Quest.Objectives.Add(FString(TEXT("Run the press while the sweep passes")));
		Quest.Reward = FString(TEXT("FAR trust +1, the truth, printed (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B1"));
			Stage.Objective = FString(TEXT("Reach the basement press."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B2"));
			Stage.Objective = FString(TEXT("Collect ink and paper for the press."));
			Stage.Mechanic = FString(TEXT("checklist: ink, paper"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B3"));
			Stage.Objective = FString(TEXT("Run the press while the sweep passes."));
			Stage.Mechanic = FString(TEXT("hold (10 s): run the press"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B4"));
			Stage.Objective = FString(TEXT("Hold still while the checkpoint sweep passes the basement."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the sweep passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B5"));
			Stage.Objective = FString(TEXT("Talk to the printer who keeps the press alive."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_PRINT.B6"));
			Stage.Objective = FString(TEXT("Get the printed papers out of the basement."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S4_WINDOW"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Window"));
		Quest.Giver = FString(TEXT("None - found in the world"));
		Quest.Summary = FString(TEXT("A woman watches from a ruined window in Riverside. She does not come down. She does not have to. Leave food, knock twice, and read the letter she leaves for you."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the ruined window in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Leave food and the letter")));
		Quest.Objectives.Add(FString(TEXT("Wait out the guard, and read her answer")));
		Quest.Reward = FString(TEXT("Story. The woman at the window, and the husband in the basement."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S5 - the window is whole again, and empty."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B1"));
			Stage.Objective = FString(TEXT("Reach the ruined window in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B2"));
			Stage.Objective = FString(TEXT("Leave food and the letter at the window."));
			Stage.Mechanic = FString(TEXT("checklist: food, the letter"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B3"));
			Stage.Objective = FString(TEXT("Use Timeline Sight on the window."));
			Stage.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B4"));
			Stage.Objective = FString(TEXT("Hold still while the guard passes the window."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the guard passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B5"));
			Stage.Objective = FString(TEXT("Talk to the woman at the window."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_WINDOW.B6"));
			Stage.Objective = FString(TEXT("Read the answer she leaves at the window."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S5_LIBRARY"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Library Card"));
		Quest.Giver = FString(TEXT("The Librarian, Riverside library"));
		Quest.Summary = FString(TEXT("The city woke up whole, and the library got its books back - including one card, in a young man's handwriting, that was never supposed to be there. Return the overdue stack, and put the card where it belongs."));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Reach the Riverside library")));
		Quest.Objectives.Add(FString(TEXT("Find the card and the overdue stack")));
		Quest.Objectives.Add(FString(TEXT("Reshelve the books, and report back")));
		Quest.Reward = FString(TEXT("Story. The library, whole, and one card that remembers."));
		Quest.ExpiresNote = FString(TEXT("Never erased - the reset keeps the books."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B1"));
			Stage.Objective = FString(TEXT("Reach the Riverside library."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B2"));
			Stage.Objective = FString(TEXT("Find the card and the overdue stack."));
			Stage.Mechanic = FString(TEXT("checklist: the card, the overdue stack"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B3"));
			Stage.Objective = FString(TEXT("Reshelve the returned books."));
			Stage.Mechanic = FString(TEXT("hold (5 s): reshelve the books"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B4"));
			Stage.Objective = FString(TEXT("Hold still while the librarian does her rounds."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the librarian passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B5"));
			Stage.Objective = FString(TEXT("Talk to the librarian who files the impossible."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_LIBRARY.B6"));
			Stage.Objective = FString(TEXT("Report back to the library desk."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_BANNERS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Banners"));
		Quest.Giver = FString(TEXT("The sign painter, Downtown plaza"));
		Quest.Summary = FString(TEXT("The morning after the gala, the plaza needs its banners painted before the press conference. Gold paint, a steady hand, and a city that already believes."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Reach the sign shop on the plaza")));
		Quest.Objectives.Add(FString(TEXT("Collect paint and a brush")));
		Quest.Objectives.Add(FString(TEXT("Paint the first banner")));
		Quest.Reward = FString(TEXT("Story. The banners, painted gold, the morning after."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1 - the plaza is a memory by then."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B1"));
			Stage.Objective = FString(TEXT("Reach the sign shop on the plaza."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B2"));
			Stage.Objective = FString(TEXT("Collect paint and a brush."));
			Stage.Mechanic = FString(TEXT("checklist: paint, a brush"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B3"));
			Stage.Objective = FString(TEXT("Paint the first banner."));
			Stage.Mechanic = FString(TEXT("hold (5 s): paint the first banner"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B4"));
			Stage.Objective = FString(TEXT("Hold still while the press crowd passes the plaza."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the press crowd passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B5"));
			Stage.Objective = FString(TEXT("Talk to the sign painter who paints the city gold."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_BANNERS.B6"));
			Stage.Objective = FString(TEXT("Hang the first banner on the plaza."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1_MARKET"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Morning Market"));
		Quest.Giver = FString(TEXT("The stallholder, Riverside market"));
		Quest.Summary = FString(TEXT("The market opens at dawn, whatever the timeline did overnight. Bread, apples, and a stallholder who has sold in this square for thirty years."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Reach the Riverside market")));
		Quest.Objectives.Add(FString(TEXT("Buy bread and apples")));
		Quest.Objectives.Add(FString(TEXT("Haggle, and report back")));
		Quest.Reward = FString(TEXT("Story. The market, and the woman who keeps it open."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S1b - the market square is a Rivers storefront then."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B1"));
			Stage.Objective = FString(TEXT("Reach the Riverside market."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B2"));
			Stage.Objective = FString(TEXT("Buy bread and apples."));
			Stage.Mechanic = FString(TEXT("checklist: bread, apples"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B3"));
			Stage.Objective = FString(TEXT("Haggle over the price."));
			Stage.Mechanic = FString(TEXT("hold (5 s): haggle over the price"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B4"));
			Stage.Objective = FString(TEXT("Hold still while the Squad patrol passes the market."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B5"));
			Stage.Objective = FString(TEXT("Talk to the stallholder who keeps the market open."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_MARKET.B6"));
			Stage.Objective = FString(TEXT("Report back to the market square."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_BRIDGE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Bridge Keeper"));
		Quest.Giver = FString(TEXT("The bridge keeper, Harbor bridge"));
		Quest.Summary = FString(TEXT("After the Fracture, the bridge lamp is the only light on the river. Oil, rope, and a keeper who has lit it every night since before the war."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.AvailableIn.Add(FName(TEXT("S2a")));
		Quest.Objectives.Add(FString(TEXT("Reach the Harbor bridge")));
		Quest.Objectives.Add(FString(TEXT("Fetch lamp oil and rope")));
		Quest.Objectives.Add(FString(TEXT("Light the bridge lamp")));
		Quest.Reward = FString(TEXT("Story. The bridge lamp, and the keeper who lights it."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S3 - martial law closes the bridge."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B1"));
			Stage.Objective = FString(TEXT("Reach the Harbor bridge."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B2"));
			Stage.Objective = FString(TEXT("Fetch lamp oil and rope."));
			Stage.Mechanic = FString(TEXT("checklist: lamp oil, rope"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B3"));
			Stage.Objective = FString(TEXT("Light the bridge lamp."));
			Stage.Mechanic = FString(TEXT("hold (5 s): light the bridge lamp"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes the bridge."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the patrol passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B5"));
			Stage.Objective = FString(TEXT("Talk to the keeper who lights the lamp."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_BRIDGE.B6"));
			Stage.Objective = FString(TEXT("Report back to the bridge steps."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_WIRE"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Wire"));
		Quest.Giver = FString(TEXT("FAR wire-runner, Riverside wall"));
		Quest.Summary = FString(TEXT("The Squad cuts the radio, so the FAR runs a wire along the wall instead. Wire, tape, and one quiet hour while the sweep passes below."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.Objectives.Add(FString(TEXT("Reach the wall")));
		Quest.Objectives.Add(FString(TEXT("Collect wire and tape")));
		Quest.Objectives.Add(FString(TEXT("Run the wire while the sweep passes")));
		Quest.Reward = FString(TEXT("FAR trust +1, the wire, humming (story)"));
		Quest.ExpiresNote = FString(TEXT("Never erased while S3/S3a lasts."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B1"));
			Stage.Objective = FString(TEXT("Reach the wall where the wire runs."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B2"));
			Stage.Objective = FString(TEXT("Collect wire and tape."));
			Stage.Mechanic = FString(TEXT("checklist: wire, tape"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B3"));
			Stage.Objective = FString(TEXT("Run the wire while the sweep passes."));
			Stage.Mechanic = FString(TEXT("hold (10 s): run the wire"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the sweep passes the wall."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the sweep passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B5"));
			Stage.Objective = FString(TEXT("Talk to the runner who carries the wire."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_WIRE.B6"));
			Stage.Objective = FString(TEXT("Get the wire's message to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S4_SHOP"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Corner Shop"));
		Quest.Giver = FString(TEXT("The shopkeeper, Riverside corner shop"));
		Quest.Summary = FString(TEXT("One shop is still open in the ruined city, and its keeper will not leave it. Candles, tinned food, and a door that stays unlocked for anyone who knocks twice."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the corner shop in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Buy candles and tinned food")));
		Quest.Objectives.Add(FString(TEXT("Wait out the guard, and report back")));
		Quest.Reward = FString(TEXT("Story. The corner shop, and the keeper who will not leave it."));
		Quest.ExpiresNote = FString(TEXT("Erased when the world hits S5 - the shop is whole again, and ordinary."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B1"));
			Stage.Objective = FString(TEXT("Reach the corner shop in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B2"));
			Stage.Objective = FString(TEXT("Buy candles and tinned food."));
			Stage.Mechanic = FString(TEXT("checklist: candles, tinned food"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B3"));
			Stage.Objective = FString(TEXT("Use Timeline Sight on the shop."));
			Stage.Mechanic = FString(TEXT("sight: hold (3 s), +3 headache"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B4"));
			Stage.Objective = FString(TEXT("Hold still while the guard passes the shop."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the guard passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B5"));
			Stage.Objective = FString(TEXT("Talk to the keeper who will not leave her shop."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_SHOP.B6"));
			Stage.Objective = FString(TEXT("Report back to the shop door."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S5_ARCHIVE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Archive"));
		Quest.Giver = FString(TEXT("The archivist, Riverside archive"));
		Quest.Summary = FString(TEXT("The city woke up whole, and the archive got its files back - including a 1900 ledger and a 1978 file that were never supposed to survive. Reshelve them, and ask the archivist what he remembers."));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Reach the Riverside archive")));
		Quest.Objectives.Add(FString(TEXT("Find the 1900 ledger and the 1978 file")));
		Quest.Objectives.Add(FString(TEXT("Reshelve the archive, and report back")));
		Quest.Reward = FString(TEXT("Story. The archive, whole, and two files that remember."));
		Quest.ExpiresNote = FString(TEXT("Never erased - the reset keeps the files."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B1"));
			Stage.Objective = FString(TEXT("Reach the Riverside archive."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B2"));
			Stage.Objective = FString(TEXT("Find the 1900 ledger and the 1978 file."));
			Stage.Mechanic = FString(TEXT("checklist: the 1900 ledger, the 1978 file"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B3"));
			Stage.Objective = FString(TEXT("Reshelve the archive files."));
			Stage.Mechanic = FString(TEXT("hold (5 s): reshelve the files"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the archivist does his rounds."));
			Stage.Mechanic = FString(TEXT("stealth: hold (5 s) while the archivist passes"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B5"));
			Stage.Objective = FString(TEXT("Talk to the archivist who files the impossible."));
			Stage.Mechanic = FString(TEXT("dialogue: the choice is the beat"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_ARCHIVE.B6"));
			Stage.Objective = FString(TEXT("Report back to the archive desk."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_FLOWERS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Flowers"));
		Quest.Giver = FString(TEXT("The florist, Downtown plaza"));
		Quest.Summary = FString(TEXT("The morning of the gala, the florist's stall needs its order filled - white lilies and red roses - before the press crowd arrives."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Reach the florist's stall on the plaza")));
		Quest.Objectives.Add(FString(TEXT("Collect white lilies and red roses")));
		Quest.Objectives.Add(FString(TEXT("Tie the bouquet, and carry it to the hall")));
		Quest.Reward = FString(TEXT("Story. The bouquet on the gala table, and a lily pressed in the book."));
		Quest.ExpiresNote = FString(TEXT("The bouquet is on the gala table in S0; a white lily is still pressed in the book in S1."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B1"));
			Stage.Objective = FString(TEXT("Find the florist's stall in the plaza."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B2"));
			Stage.Objective = FString(TEXT("Collect the florist's order: white lilies and red roses."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B3"));
			Stage.Objective = FString(TEXT("Hold the arrangement steady while the florist ties it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B4"));
			Stage.Objective = FString(TEXT("Hold still while the press crowd passes the stall."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B5"));
			Stage.Objective = FString(TEXT("Ask the florist why the lilies matter."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_FLOWERS.B6"));
			Stage.Objective = FString(TEXT("Carry the bouquet to the gala hall."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1_PHOTOS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Photographs"));
		Quest.Giver = FString(TEXT("The press photographer, Downtown darkroom"));
		Quest.Summary = FString(TEXT("The press photographer has two negatives - the gala and the march - and one print to develop before the patrol passes the darkroom door."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.Objectives.Add(FString(TEXT("Reach the darkroom")));
		Quest.Objectives.Add(FString(TEXT("Collect the gala and march negatives")));
		Quest.Objectives.Add(FString(TEXT("Develop the print, and carry it to the market")));
		Quest.Reward = FString(TEXT("Story. The gala print, pinned at the market stall."));
		Quest.ExpiresNote = FString(TEXT("The print is pinned at the market stall in S1; a copy still hangs in the darkroom in S1a."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B1"));
			Stage.Objective = FString(TEXT("Find the press photographer's darkroom."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B2"));
			Stage.Objective = FString(TEXT("Collect the photographer's negatives: the gala and the march."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B3"));
			Stage.Objective = FString(TEXT("Hold the print in the developer until the image comes up."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes the darkroom door."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B5"));
			Stage.Objective = FString(TEXT("Ask the photographer what the gala photo is for."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_PHOTOS.B6"));
			Stage.Objective = FString(TEXT("Carry the print to the market stall."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_DOCTOR"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Doctor"));
		Quest.Giver = FString(TEXT("The doctor, Harbour clinic"));
		Quest.Summary = FString(TEXT("The harbour clinic is a borrowed room above the water - a cot, a lamp, and a queue that never gets shorter. Bandages, saline, and one steady hand with the lamp."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.Objectives.Add(FString(TEXT("Reach the clinic at the harbour")));
		Quest.Objectives.Add(FString(TEXT("Collect bandages and saline")));
		Quest.Objectives.Add(FString(TEXT("Hold the lamp while the doctor tends the wound")));
		Quest.Reward = FString(TEXT("Story. The clinic door, left open for the next patient."));
		Quest.ExpiresNote = FString(TEXT("The clinic door is open in S2; the lamp is still lit in the window in S3."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B1"));
			Stage.Objective = FString(TEXT("Find the doctor's clinic at the harbour."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B2"));
			Stage.Objective = FString(TEXT("Collect the clinic's supplies: bandages and saline."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B3"));
			Stage.Objective = FString(TEXT("Hold the lamp steady while the doctor tends the wound."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B4"));
			Stage.Objective = FString(TEXT("Hold still while the doctor's rounds pass the harbour."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B5"));
			Stage.Objective = FString(TEXT("Ask the doctor why she stays."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_DOCTOR.B6"));
			Stage.Objective = FString(TEXT("Leave the clinic door open for the next patient."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_BAKER"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Baker"));
		Quest.Giver = FString(TEXT("FAR baker, Riverside bakery"));
		Quest.Summary = FString(TEXT("The FAR baker feeds the people hiding upstairs - flour, yeast, and one quiet hour while the sweep passes the bakery. The oven has been lit since before the wall."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.Objectives.Add(FString(TEXT("Reach the bakery in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect flour and yeast")));
		Quest.Objectives.Add(FString(TEXT("Knead the dough, and carry the loaves to the safe house")));
		Quest.Reward = FString(TEXT("FAR trust +1, the loaves at the safe house (story)"));
		Quest.ExpiresNote = FString(TEXT("The loaves are at the safe house in S3; the bakery's oven is still warm in S3a."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B1"));
			Stage.Objective = FString(TEXT("Find the FAR baker's bakery in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B2"));
			Stage.Objective = FString(TEXT("Collect the baker's ingredients: flour and yeast."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B3"));
			Stage.Objective = FString(TEXT("Hold the dough steady while the baker kneads it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the sweep passes the bakery."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B5"));
			Stage.Objective = FString(TEXT("Ask the baker who the bread is for."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_BAKER.B6"));
			Stage.Objective = FString(TEXT("Carry the loaves to the safe house."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S4_GARDENER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Gardener"));
		Quest.Giver = FString(TEXT("The gardener, Riverside garden"));
		Quest.Summary = FString(TEXT("The garden is the only green thing left in the torn city - a walled plot, tended by one old man who keeps planting because the city will need a garden when it comes back. Look at what it was, through Sight."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the garden in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect seeds and a trowel")));
		Quest.Objectives.Add(FString(TEXT("Use Timeline Sight on the garden - look only")));
		Quest.Reward = FString(TEXT("Story. The garden gate, left open for the next gardener."));
		Quest.ExpiresNote = FString(TEXT("The garden gate is open in S4; a seedling still grows in the window box in S5."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B1"));
			Stage.Objective = FString(TEXT("Find the gardener's garden in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B2"));
			Stage.Objective = FString(TEXT("Collect the gardener's tools: seeds and a trowel."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B3"));
			Stage.Objective = FString(TEXT("Use Timeline Sight on the garden \u2014 look at what it was."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the watch passes the garden wall."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B5"));
			Stage.Objective = FString(TEXT("Ask the gardener why he keeps planting."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_GARDENER.B6"));
			Stage.Objective = FString(TEXT("Leave the garden gate open for the next gardener."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S5_CLOCK"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Clock"));
		Quest.Giver = FString(TEXT("The clockmaker, Downtown clock tower"));
		Quest.Summary = FString(TEXT("The clock tower has been silent since the night the wall went up. A gear, a key, and one winding - the first tick in years."));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Reach the clock tower in Downtown")));
		Quest.Objectives.Add(FString(TEXT("Collect a gear and a key")));
		Quest.Objectives.Add(FString(TEXT("Wind the clock, and watch the face from the square")));
		Quest.Reward = FString(TEXT("Story. The clock face, lit, and the city keeping its time again."));
		Quest.ExpiresNote = FString(TEXT("The clock face is lit in S5; the city keeps its time again."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B1"));
			Stage.Objective = FString(TEXT("Find the clockmaker's tower in Downtown."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B2"));
			Stage.Objective = FString(TEXT("Collect the clockmaker's parts: a gear and a key."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B3"));
			Stage.Objective = FString(TEXT("Hold the gear steady while the clockmaker winds the clock."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B4"));
			Stage.Objective = FString(TEXT("Hold still while the clock strikes the hour."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B5"));
			Stage.Objective = FString(TEXT("Ask the clockmaker why the clock matters."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_CLOCK.B6"));
			Stage.Objective = FString(TEXT("Watch the clock face from the square."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_POSTMAN"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Postman's Round"));
		Quest.Giver = FString(TEXT("The postman, Downtown post office"));
		Quest.Summary = FString(TEXT("The postman walks his round every day, even with the wall up. The letters still go to every door in Downtown."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Reach the post office in Downtown")));
		Quest.Objectives.Add(FString(TEXT("Collect the letters and the parcel")));
		Quest.Objectives.Add(FString(TEXT("Walk the round, and watch the first letter arrive")));
		Quest.Reward = FString(TEXT("Story. The round, still running, and a letter that still arrives."));
		Quest.ExpiresNote = FString(TEXT("The round still runs in S1; a letter still arrives in S1."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B1"));
			Stage.Objective = FString(TEXT("Find the post office in Downtown."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B2"));
			Stage.Objective = FString(TEXT("Collect the postman's mail: the letters and the parcel."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B3"));
			Stage.Objective = FString(TEXT("Hold the mail steady while the postman sorts it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B4"));
			Stage.Objective = FString(TEXT("Hold still while the mail van passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B5"));
			Stage.Objective = FString(TEXT("Ask the postman about the letters."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_POSTMAN.B6"));
			Stage.Objective = FString(TEXT("Walk the round, and watch the first letter arrive."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1_SEAMSTRESS"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Seamstress's Dress"));
		Quest.Giver = FString(TEXT("The seamstress, Riverside tailor shop"));
		Quest.Summary = FString(TEXT("The seamstress keeps a wedding dress in the window, for a wedding that never happened. She mends it still."));
		Quest.AvailableIn.Add(FName(TEXT("S1")));
		Quest.Objectives.Add(FString(TEXT("Reach the tailor shop in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect thread and buttons")));
		Quest.Objectives.Add(FString(TEXT("Mend the dress, and watch the sign from the street")));
		Quest.Reward = FString(TEXT("Story. The dress, mended, and the shop's sign still hanging."));
		Quest.ExpiresNote = FString(TEXT("The tailor shop's sign still hangs in S1a."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B1"));
			Stage.Objective = FString(TEXT("Find the tailor shop in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B2"));
			Stage.Objective = FString(TEXT("Collect the seamstress's notions: thread and buttons."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B3"));
			Stage.Objective = FString(TEXT("Hold the fabric steady while the seamstress pins it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B5"));
			Stage.Objective = FString(TEXT("Ask the seamstress about the dress."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1_SEAMSTRESS.B6"));
			Stage.Objective = FString(TEXT("Watch the tailor shop's sign from the street."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_LIGHTHOUSE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Lighthouse Lamp"));
		Quest.Giver = FString(TEXT("The lighthouse keeper, Harbor lighthouse"));
		Quest.Summary = FString(TEXT("The lighthouse lamp is dark, but the keeper keeps the oil ready. The ships do not care who is on the throne."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.Objectives.Add(FString(TEXT("Reach the lighthouse in Harbor")));
		Quest.Objectives.Add(FString(TEXT("Collect lamp oil and a wick")));
		Quest.Objectives.Add(FString(TEXT("Ready the lamp, and watch the harbour from the cliff")));
		Quest.Reward = FString(TEXT("Story. The lamp, ready, and the light the harbour still trusts."));
		Quest.ExpiresNote = FString(TEXT("The lighthouse lamp still burns in S3."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B1"));
			Stage.Objective = FString(TEXT("Find the lighthouse in Harbor."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B2"));
			Stage.Objective = FString(TEXT("Collect the keeper's supplies: lamp oil and a wick."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B3"));
			Stage.Objective = FString(TEXT("Use Timeline Sight on the lighthouse \u2014 look only."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol boat passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B5"));
			Stage.Objective = FString(TEXT("Ask the keeper about the lamp."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_LIGHTHOUSE.B6"));
			Stage.Objective = FString(TEXT("Watch the lighthouse lamp from the cliff."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_RUNNER"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Runner's Route"));
		Quest.Giver = FString(TEXT("The runner, Riverside wall"));
		Quest.Summary = FString(TEXT("The runner carries messages past the patrol, twice a day, along the wall. The codes are in his head."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.Objectives.Add(FString(TEXT("Reach the wall in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect the messages and the codes")));
		Quest.Objectives.Add(FString(TEXT("Run the route, and watch the safe house door from the alley")));
		Quest.Reward = FString(TEXT("Story. The route, still running, and the patrol that never looked down."));
		Quest.ExpiresNote = FString(TEXT("The runner's route still runs in S3a."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B1"));
			Stage.Objective = FString(TEXT("Find the runner at the wall in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B2"));
			Stage.Objective = FString(TEXT("Collect the runner's messages and the codes."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B3"));
			Stage.Objective = FString(TEXT("Hold the signal while the runner watches the patrol."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the sweep passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B5"));
			Stage.Objective = FString(TEXT("Ask the runner about the route."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_RUNNER.B6"));
			Stage.Objective = FString(TEXT("Run the route, and watch the safe house door from the alley."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S4_BOOKSELLER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Bookseller's Shelf"));
		Quest.Giver = FString(TEXT("The bookseller, Downtown bookshop"));
		Quest.Summary = FString(TEXT("The Squad burned the books they could find, but they never found the shelf behind the shelf. The poetry is still there."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the bookshop in Downtown")));
		Quest.Objectives.Add(FString(TEXT("Collect the books and the ledger")));
		Quest.Objectives.Add(FString(TEXT("Hide the books, and watch the door from the square")));
		Quest.Reward = FString(TEXT("Story. The books, hidden, and a door that stays unlocked."));
		Quest.ExpiresNote = FString(TEXT("The bookshop's door stays unlocked in S5."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B1"));
			Stage.Objective = FString(TEXT("Find the bookshop in Downtown."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B2"));
			Stage.Objective = FString(TEXT("Collect the bookseller's books and the ledger."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B3"));
			Stage.Objective = FString(TEXT("Hold the shelf steady while the bookseller hides the books."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the watch passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B5"));
			Stage.Objective = FString(TEXT("Ask the bookseller about the books."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_BOOKSELLER.B6"));
			Stage.Objective = FString(TEXT("Watch the bookshop's door from the square."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S5_BEEKEEPER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Beekeeper's Hives"));
		Quest.Giver = FString(TEXT("The beekeeper, Riverside rooftop"));
		Quest.Summary = FString(TEXT("The bees came back before the people did. The hives stay on the roof, and the honey is the proof."));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Reach the rooftop in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect honey and wax")));
		Quest.Objectives.Add(FString(TEXT("Tend the hives, and watch the roof from the street")));
		Quest.Reward = FString(TEXT("Story. The beekeeper's hives, kept, and the city coming back."));
		Quest.ExpiresNote = FString(TEXT("The hives stay on the roof in S5."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B1"));
			Stage.Objective = FString(TEXT("Find the beekeeper's rooftop in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B2"));
			Stage.Objective = FString(TEXT("Collect the beekeeper's harvest: honey and wax."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B3"));
			Stage.Objective = FString(TEXT("Hold the frame steady while the beekeeper checks the hive."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the bees settle."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B5"));
			Stage.Objective = FString(TEXT("Ask the beekeeper about the bees."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_BEEKEEPER.B6"));
			Stage.Objective = FString(TEXT("Watch the hives from the street."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S0_UNDERTAKER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Undertaker's Ledger"));
		Quest.Giver = FString(TEXT("The undertaker, Downtown parlour"));
		Quest.Summary = FString(TEXT("The Squad wants the burial ledger \u2014 the names of the dead, so the dead can be uncounted. The undertaker keeps the names written, and Josh helps him keep them."));
		Quest.AvailableIn.Add(FName(TEXT("S0")));
		Quest.Objectives.Add(FString(TEXT("Reach the parlour in Downtown")));
		Quest.Objectives.Add(FString(TEXT("Collect the ledger and the shroud")));
		Quest.Objectives.Add(FString(TEXT("Record the names, and watch the burial ground from the square")));
		Quest.Reward = FString(TEXT("Story, and 40 scrip. The dead, still named, and a ledger the Squad did not get."));
		Quest.ExpiresNote = FString(TEXT("The ledger is still kept in S1; the dead are still named."));
		Quest.ScripPayout = 40;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B1"));
			Stage.Objective = FString(TEXT("Find the undertaker's parlour in Downtown."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B2"));
			Stage.Objective = FString(TEXT("Collect the undertaker's ledger and the shroud."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B3"));
			Stage.Objective = FString(TEXT("Hold the ledger steady while the undertaker records the names."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol passes the parlour."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B5"));
			Stage.Objective = FString(TEXT("Ask the undertaker about the dead."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S0_UNDERTAKER.B6"));
			Stage.Objective = FString(TEXT("Watch the burial ground from the square."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S1A_CLOCKMAKER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Harbour Clock"));
		Quest.Giver = FString(TEXT("The harbour clockmaker, ferry office"));
		Quest.Summary = FString(TEXT("The ferry-office clock stopped the night the Squad took the river, and the ferry only leaves on the clock. The clockmaker winds it, and Josh helps him wind it."));
		Quest.AvailableIn.Add(FName(TEXT("S1a")));
		Quest.Objectives.Add(FString(TEXT("Reach the ferry office in Harbor")));
		Quest.Objectives.Add(FString(TEXT("Collect the oil can and the key")));
		Quest.Objectives.Add(FString(TEXT("Wind the clock, and watch the pier from the office")));
		Quest.Reward = FString(TEXT("Story, and 30 scrip. The clock, ticking, and a ferry that still leaves on time."));
		Quest.ExpiresNote = FString(TEXT("The clock still ticks in S2; the ferry still leaves on time."));
		Quest.ScripPayout = 30;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B1"));
			Stage.Objective = FString(TEXT("Find the ferry office in Harbor."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B2"));
			Stage.Objective = FString(TEXT("Collect the clockmaker's oil can and the key."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B3"));
			Stage.Objective = FString(TEXT("Hold the key steady while the clockmaker winds the clock."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the ferry leaves the pier."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B5"));
			Stage.Objective = FString(TEXT("Ask the clockmaker about the clock."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S1A_CLOCKMAKER.B6"));
			Stage.Objective = FString(TEXT("Watch the ferry from the pier."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S2_CAPTAIN"));
		Quest.Chain = FName(TEXT("FAR"));
		Quest.Name = FString(TEXT("The Captain's Crossing"));
		Quest.Giver = FString(TEXT("The ferry captain, Harbor landing"));
		Quest.Summary = FString(TEXT("The captain ferries people across the river under the Squad's curfew. His manifest is the FAR's quiet network on paper, and the river is not on the Squad's map."));
		Quest.AvailableIn.Add(FName(TEXT("S2")));
		Quest.Objectives.Add(FString(TEXT("Reach the landing in Harbor")));
		Quest.Objectives.Add(FString(TEXT("Collect the manifest and the lantern")));
		Quest.Objectives.Add(FString(TEXT("Cross the river, and watch the far bank from the pier")));
		Quest.Reward = FString(TEXT("FAR trust +1, and 50 scrip. The crossing, still running, and the river that still carries people."));
		Quest.ExpiresNote = FString(TEXT("The crossing still runs in S3."));
		Quest.ScripPayout = 50;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B1"));
			Stage.Objective = FString(TEXT("Find the ferry landing in Harbor."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B2"));
			Stage.Objective = FString(TEXT("Collect the captain's manifest and the lantern."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B3"));
			Stage.Objective = FString(TEXT("Hold the tiller steady while the captain reads the river."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol boat passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B5"));
			Stage.Objective = FString(TEXT("Ask the captain about the river."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S2_CAPTAIN.B6"));
			Stage.Objective = FString(TEXT("Watch the crossing from the pier."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S3_APPRENTICE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Apprentice's Type"));
		Quest.Giver = FString(TEXT("The print-shop apprentice, Downtown print shop"));
		Quest.Summary = FString(TEXT("The Squad wants the print shop's type. The apprentice prints the FAR paper after dark, and the type is hidden where the Squad never looked."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.Objectives.Add(FString(TEXT("Reach the print shop in Downtown")));
		Quest.Objectives.Add(FString(TEXT("Collect the type case and the ink")));
		Quest.Objectives.Add(FString(TEXT("Set the type, and watch the press from the alley")));
		Quest.Reward = FString(TEXT("Story, and 20 scrip. The type, hidden, and a press that still prints."));
		Quest.ExpiresNote = FString(TEXT("The press still prints in S3a."));
		Quest.ScripPayout = 20;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B1"));
			Stage.Objective = FString(TEXT("Find the print shop in Downtown."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B2"));
			Stage.Objective = FString(TEXT("Collect the apprentice's type case and the ink."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B3"));
			Stage.Objective = FString(TEXT("Hold the press steady while the apprentice sets the type."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the Squad van passes the shop."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B5"));
			Stage.Objective = FString(TEXT("Ask the apprentice about the type."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S3_APPRENTICE.B6"));
			Stage.Objective = FString(TEXT("Watch the press from the alley."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S4_ICEHOUSE"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Icehouse Keeper"));
		Quest.Giver = FString(TEXT("The icehouse keeper, Riverside icehouse"));
		Quest.Summary = FString(TEXT("The ice keeps the clinic's medicine cold and the safe house's food fresh. The Squad cut the ice deliveries, but the river still freezes."));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Reach the icehouse in Riverside")));
		Quest.Objectives.Add(FString(TEXT("Collect the saw and the tongs")));
		Quest.Objectives.Add(FString(TEXT("Cut the ice, and watch the icehouse from the yard")));
		Quest.Reward = FString(TEXT("Story, and 35 scrip. The ice, cut, and a clinic that stays cold."));
		Quest.ExpiresNote = FString(TEXT("The icehouse still cuts ice in S5."));
		Quest.ScripPayout = 35;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B1"));
			Stage.Objective = FString(TEXT("Find the icehouse in Riverside."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B2"));
			Stage.Objective = FString(TEXT("Collect the keeper's saw and the tongs."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B3"));
			Stage.Objective = FString(TEXT("Hold the block steady while the keeper cuts the ice."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B4"));
			Stage.Objective = FString(TEXT("Hold still while the cold-store van passes."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B5"));
			Stage.Objective = FString(TEXT("Ask the keeper about the ice."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S4_ICEHOUSE.B6"));
			Stage.Objective = FString(TEXT("Watch the icehouse from the yard."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_S5_DAUGHTER"));
		Quest.Chain = FName(TEXT("World"));
		Quest.Name = FString(TEXT("The Keeper's Daughter"));
		Quest.Giver = FString(TEXT("The lighthouse keeper's daughter, Harbor cottage"));
		Quest.Summary = FString(TEXT("The keeper's daughter keeps the log and trims the wick. The lamp is the harbour's promise, and the log is its memory \u2014 somebody has to write down that the light was lit."));
		Quest.AvailableIn.Add(FName(TEXT("S5")));
		Quest.Objectives.Add(FString(TEXT("Reach the cottage in Harbor")));
		Quest.Objectives.Add(FString(TEXT("Collect the logbook and the wick")));
		Quest.Objectives.Add(FString(TEXT("Trim the wick, and watch the lamp from the cliff")));
		Quest.Reward = FString(TEXT("Story, and 25 scrip. The log, still kept, and a lamp whose history is still written."));
		Quest.ExpiresNote = FString(TEXT("The log is still kept in S5."));
		Quest.ScripPayout = 25;
		Quest.HistoricChapter = NAME_None;
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B1"));
			Stage.Objective = FString(TEXT("Find the lighthouse cottage in Harbor."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B2"));
			Stage.Objective = FString(TEXT("Collect the daughter's logbook and the wick."));
			Stage.Mechanic = FString(TEXT("collect"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B3"));
			Stage.Objective = FString(TEXT("Hold the lamp steady while the daughter trims the wick."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B4"));
			Stage.Objective = FString(TEXT("Hold still while the patrol boat passes the cottage."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B5"));
			Stage.Objective = FString(TEXT("Ask the daughter about the lamp."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("Q_S5_DAUGHTER.B6"));
			Stage.Objective = FString(TEXT("Watch the lamp from the cliff."));
			Stage.Mechanic = FString(TEXT("walk"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_CHINA"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("Paper, 105 CE"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Luoyang, Han China"));
		Quest.Summary = FString(TEXT("The Death Squad wants Cai Lun dead before he shows paper to Emperor He. Go back to Luoyang, 105 CE, and save him."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Learn the paper recipe (3 steps)")));
		Quest.Objectives.Add(FString(TEXT("Stop the Squad's man \u2014 intervene, or distract him")));
		Quest.Objectives.Add(FString(TEXT("See the presentation through")));
		Quest.Reward = FString(TEXT("Micro-ripple: the Lakemont library's oldest paper is dated 105 CE"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H1"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.1"));
			Stage.Objective = FString(TEXT("105 CE. Luoyang. Walk to the paper workshop."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: the paper, drying on the frames."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the steps of making paper. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.4"));
			Stage.Objective = FString(TEXT("Work out which material goes to which step. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.5"));
			Stage.Objective = FString(TEXT("The Squad's man moves toward Cai Lun. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.7"));
			Stage.Objective = FString(TEXT("Hold the paper up as Cai Lun presents it. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.7a"));
			Stage.Objective = FString(TEXT("Take a sample sheet from the drying frame, while the Squad's man is led away."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.7b"));
			Stage.Objective = FString(TEXT("Cai Lun signs the presentation. Give him your inkstone, or keep it."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H1B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Paper survives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_FLORENCE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Duomo, 1478"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Florence"));
		Quest.Summary = FString(TEXT("The Pazzi conspiracy, Easter Sunday, with the Death Squad backing the assassins. Save Lorenzo de' Medici in the Duomo."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the conspiracy (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Warn one brother \u2014 you cannot warn both")));
		Quest.Objectives.Add(FString(TEXT("Get Lorenzo to the sacristy alive")));
		Quest.Reward = FString(TEXT("Micro-ripple: Lakemont's art museum has a Medici wing"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H2"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.1"));
			Stage.Objective = FString(TEXT("1478. Florence. Walk to the Duomo."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: the Mass, and the daggers under the cloaks."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the conspiracy, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.4"));
			Stage.Objective = FString(TEXT("Lorenzo and Giuliano are both here. Warn one of them \u2014 you cannot warn both."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.4a"));
			Stage.Objective = FString(TEXT("Three pieces from the flickers \u2014 a dagger, a letter, a bell. Link each to what it proves."));
			Stage.Mechanic = FString(TEXT("puzzle: link 3 pieces of the conspiracy (D.link)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.5"));
			Stage.Objective = FString(TEXT("The assassins move. Stop them \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the assassins go."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.7"));
			Stage.Objective = FString(TEXT("Take the coin from the floor. An Echo \u2014 an object from an erased timeline."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.7a"));
			Stage.Objective = FString(TEXT("Timeline Sight: the piazza, after \u2014 the crowd thinning, the Squad's men melting into it."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.7b"));
			Stage.Objective = FString(TEXT("Ring the Duomo bells \u2014 the signal that Lorenzo lives."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H2B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Lorenzo lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_KYOTO"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Inn, 1867"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Kyoto"));
		Quest.Summary = FString(TEXT("Sakamoto Ryoma is about to be assassinated at the Omiya inn, and the Death Squad is with the assassins. Get him out the back door."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Work out the escape route (3 steps, in order)")));
		Quest.Objectives.Add(FString(TEXT("Stop the assassins on the stairs")));
		Quest.Objectives.Add(FString(TEXT("Hold the back door while Ryoma slips out")));
		Quest.Reward = FString(TEXT("Micro-ripple: a letter from Ryoma is in the Lakemont archive"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H3"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.1"));
			Stage.Objective = FString(TEXT("1867. Kyoto. Walk to the Omiya inn."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Ryoma at the table, writing the future."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the night, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.4"));
			Stage.Objective = FString(TEXT("Work out Ryoma's escape route. Place the steps in order."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.5"));
			Stage.Objective = FString(TEXT("The assassins move toward the stairs. Stop them \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the assassins go."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.7"));
			Stage.Objective = FString(TEXT("Hold the back door while Ryoma slips out. Do not let go."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.7a"));
			Stage.Objective = FString(TEXT("Timeline Sight: the snow street \u2014 the assassins searching house by house, finding nothing."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.7b"));
			Stage.Objective = FString(TEXT("Ryoma's letter is on the table. Copy it, or leave it where he wrote it."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H3B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Ryoma lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_EGYPT"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The First Pyramid"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Saqqara"));
		Quest.Summary = FString(TEXT("The Death Squad wants Imhotep dead before Djoser's step pyramid rises. Save the architect at Saqqara."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Speak to Imhotep, or warn the overseer")));
		Quest.Objectives.Add(FString(TEXT("Stop the Squad's man at the ramp")));
		Quest.Objectives.Add(FString(TEXT("Pick the plan they were after")));
		Quest.Reward = FString(TEXT("Micro-ripple: the step-pyramid plan is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H4"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.1"));
			Stage.Objective = FString(TEXT("c. 2650 BCE. Saqqara. Walk to the building site."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: the pyramid, rising in steps no one has built before."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the build, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.4"));
			Stage.Objective = FString(TEXT("Imhotep is at the ramp. Speak to him, or warn the overseer instead."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.5"));
			Stage.Objective = FString(TEXT("The Squad's man moves toward the ramp. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.7"));
			Stage.Objective = FString(TEXT("Work out which plan the Squad was after. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.7a"));
			Stage.Objective = FString(TEXT("Timeline Sight: the work gang, at the ramp \u2014 the doubled guard marching the Squad's man off the site."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.7b"));
			Stage.Objective = FString(TEXT("Pick up the copper chisel the Squad's man dropped."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H4B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Imhotep lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_SYRACUSE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Circles, 212 BCE"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Syracuse"));
		Quest.Summary = FString(TEXT("A Roman soldier, egged on by a Squad agent, is about to kill Archimedes over his circles. Save him in the courtyard."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the morning (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Stop the soldier \u2014 intervene, or distract him")));
		Quest.Objectives.Add(FString(TEXT("Take the bronze mirror (Echo)")));
		Quest.Reward = FString(TEXT("Micro-ripple: Archimedes' circle diagram is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H5"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.1"));
			Stage.Objective = FString(TEXT("212 BCE. Syracuse. Walk to the courtyard."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Archimedes, drawing circles in the sand."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the morning, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.4"));
			Stage.Objective = FString(TEXT("Archimedes does not look up. Speak to him, or leave him to his circles."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.4a"));
			Stage.Objective = FString(TEXT("Three machines in the courtyard \u2014 a claw, a mirror, a screw. Link each to what it does."));
			Stage.Mechanic = FString(TEXT("puzzle: link 3 machines to what they do (D.link)"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.5"));
			Stage.Objective = FString(TEXT("The soldier raises his sword. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the soldier goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.7"));
			Stage.Objective = FString(TEXT("Take the bronze mirror from the courtyard. An Echo \u2014 an object from an erased timeline."));
			Stage.Mechanic = FString(TEXT("collectible"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.7a"));
			Stage.Objective = FString(TEXT("Timeline Sight: the street, after \u2014 the soldier reporting to the Squad agent, and the agent shaking his head."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.7b"));
			Stage.Objective = FString(TEXT("The circles are in the sand. Take a rubbing of them, or leave them untouched."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H5B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Archimedes lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_ALEXANDRIA"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Library, 415 CE"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Alexandria"));
		Quest.Summary = FString(TEXT("The Death Squad is steering the mob that will kill Hypatia outside the library in 415 CE. Go back and save her."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read her work (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each commentary to its subject")));
		Quest.Objectives.Add(FString(TEXT("Stop the mob \u2014 intervene, or distract them")));
		Quest.Reward = FString(TEXT("Micro-ripple: the Lakemont library holds Hypatia's commentary on Euclid"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H6"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.1"));
			Stage.Objective = FString(TEXT("415 CE. Alexandria. Walk to the library."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Hypatia, teaching geometry while the city argues outside."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 her work, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.4"));
			Stage.Objective = FString(TEXT("Work out which commentary goes to which subject. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.5"));
			Stage.Objective = FString(TEXT("The mob moves toward the library door. Stop them \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the Squad's man goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.7"));
			Stage.Objective = FString(TEXT("Hold the scroll up as Hypatia finishes the lesson. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H6B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Hypatia lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_FLORENCE1503"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Workshop, 1503"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Florence"));
		Quest.Summary = FString(TEXT("A patron's man has come to Leonardo da Vinci's workshop to burn the sketches. Save him \u2014 and the flying machine."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the workshop (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the sketch the Squad wants to burn")));
		Quest.Objectives.Add(FString(TEXT("Stop the patron's man \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a Leonardo sketchbook page is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H7"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.1"));
			Stage.Objective = FString(TEXT("1503. Florence. Walk to the workshop."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Leonardo, painting a smile no one can quite place."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.4"));
			Stage.Objective = FString(TEXT("Work out which sketch the Squad wants to burn. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.5"));
			Stage.Objective = FString(TEXT("The patron's man moves toward the sketches. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the patron's man goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.7"));
			Stage.Objective = FString(TEXT("Hold the flying-machine sketch up, in the light. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H7B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Leonardo lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LONDON"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Notes, 1843"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 London"));
		Quest.Summary = FString(TEXT("The Death Squad wants Ada Lovelace's Notes on the Analytical Engine destroyed before they are printed. Save her."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Work out the program (3 steps, in order)")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Objectives.Add(FString(TEXT("See the Notes through")));
		Quest.Reward = FString(TEXT("Micro-ripple: Ada Lovelace's Notes are in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H8"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.1"));
			Stage.Objective = FString(TEXT("1843. London. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Ada, writing numbers that will run a machine that does not exist yet."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.4"));
			Stage.Objective = FString(TEXT("Work out the program's steps. Place them in order."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward the desk. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.7"));
			Stage.Objective = FString(TEXT("Hold the Notes up as Ada finishes the page. Do not drop them."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H8B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Ada lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PARIS"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Shed, 1898"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Paris"));
		Quest.Summary = FString(TEXT("The Death Squad wants Marie Curie's pitchblende samples \u2014 and the woman who reads them \u2014 gone. Save her in the shed."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the shed (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each ore to the element it hides")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a copy of a Curie notebook page is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H9"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.1"));
			Stage.Objective = FString(TEXT("1898. Paris. Walk to the shed."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Marie, stirring a crucible in a shed that glows."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the shed, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.4"));
			Stage.Objective = FString(TEXT("Work out which ore hides which element. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward the bench. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.7"));
			Stage.Objective = FString(TEXT("Hold the sample up, in the light. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H9B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Marie lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_CAMBRIDGE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Paper, 1936"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Cambridge"));
		Quest.Summary = FString(TEXT("The Death Squad wants Alan Turing's 1936 paper destroyed before it is read. Save him \u2014 and the universal machine."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the college (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the table the Squad wants to destroy")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Turing's 1936 paper is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H10"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.1"));
			Stage.Objective = FString(TEXT("1936. Cambridge. Walk to the college."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Turing, writing a paper about a machine that can be any machine."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the college, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.4"));
			Stage.Objective = FString(TEXT("Work out which table the Squad wants to destroy. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward the desk. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.7"));
			Stage.Objective = FString(TEXT("Hold the paper up as Turing finishes the page. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H10B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Turing lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_MAINZ"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Press, 1455"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Mainz"));
		Quest.Summary = FString(TEXT("The Death Squad wants Johannes Gutenberg's movable type destroyed before the Bible is printed. Save him \u2014 and the press."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the press room (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of printing")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a Gutenberg page is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H11"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.1"));
			Stage.Objective = FString(TEXT("1455. Mainz. Walk to the press."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Gutenberg, setting movable type."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the press room, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.4"));
			Stage.Objective = FString(TEXT("Work out the order of printing. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward the type case. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.7"));
			Stage.Objective = FString(TEXT("Hold the first printed sheet up as the ink dries. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H11B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Gutenberg lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_ROME"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Trial, 1633"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Rome"));
		Quest.Summary = FString(TEXT("The Death Squad wants Galileo Galilei dead before the trial ends, so the Dialogue is never read again. Save him in Rome."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the court (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each observation to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Galileo's Dialogue is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H12"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.1"));
			Stage.Objective = FString(TEXT("1633. Rome. Walk to the court."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Galileo, answering questions about the Earth moving."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the court, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.4"));
			Stage.Objective = FString(TEXT("Work out what each observation proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Galileo. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.7"));
			Stage.Objective = FString(TEXT("Hold the Dialogue up as he signs the last page. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H12B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Galileo lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_SCUTARI"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Lamp, 1854"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Scutari"));
		Quest.Summary = FString(TEXT("The Death Squad wants Florence Nightingale's lamp put out in the ward at Scutari. Save her \u2014 and the counting."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the ward (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the diagram the Squad wants to destroy")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Nightingale's rose diagram is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H13"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.1"));
			Stage.Objective = FString(TEXT("1854. Scutari. Walk to the ward."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Florence Nightingale, the Lady with the Lamp, walking the ward."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the ward, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.4"));
			Stage.Objective = FString(TEXT("Work out which diagram the Squad wants to destroy. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Florence. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.7"));
			Stage.Objective = FString(TEXT("Hold the lamp up in the dark while she checks the last bed. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H13B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Florence lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_MONTGOMERY"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Seat, 1955"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Montgomery"));
		Quest.Summary = FString(TEXT("The Death Squad wants Rosa Parks harmed on the bus, before December 1. Save her. Her refusal is hers, not Josh's."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the bus (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each part of December 1 to what it leads to")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a bus seat, roped off, is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H14"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.1"));
			Stage.Objective = FString(TEXT("1955. Montgomery. Walk to the bus."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Rosa Parks, on the bus home from work, in her seat."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the bus, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.4"));
			Stage.Objective = FString(TEXT("Work out what each part of December 1 leads to. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Rosa. Stop him \u2014 directly, or by distraction. Her refusal is hers."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.7"));
			Stage.Objective = FString(TEXT("Stand by the seat while the bus waits. Do not move."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H14B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Rosa lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LANGLEY"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Numbers, 1962"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Langley"));
		Quest.Summary = FString(TEXT("The Death Squad wants Katherine Johnson's trajectory figures destroyed before Friendship 7 flies. Save her \u2014 and the numbers."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the office (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Place the 3 trajectory steps in order")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Katherine Johnson's trajectory sheet is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H15"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.1"));
			Stage.Objective = FString(TEXT("1962. Langley. Walk to the office."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Katherine Johnson, checking the numbers for a flight around the Earth."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the office, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the flight numbers. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Katherine. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.7"));
			Stage.Objective = FString(TEXT("Hold the trajectory sheet up while she checks the last figure. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H15B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Katherine lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PRAGUE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Laws, 1609"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Prague"));
		Quest.Summary = FString(TEXT("The Death Squad wants Johannes Kepler's Astronomia Nova manuscript destroyed before it is printed. Save him \u2014 and the laws."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the study (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each observation of Mars to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Kepler's Astronomia Nova is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H16"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.1"));
			Stage.Objective = FString(TEXT("1609. Prague. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Johannes Kepler, working out the orbit of Mars."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.4"));
			Stage.Objective = FString(TEXT("Work out what each observation of Mars proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Kepler. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.7"));
			Stage.Objective = FString(TEXT("Hold the chalk ellipse up while he finishes the last figure. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H16B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Kepler lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LYME"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Fossil, 1823"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Lyme Regis"));
		Quest.Summary = FString(TEXT("The Death Squad wants Mary Anning's first complete plesiosaur smashed before it is dug out. Save her \u2014 and the fossil."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the shore (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the fossil the Squad wants to smash")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a plesiosaur skeleton is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H17"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.1"));
			Stage.Objective = FString(TEXT("1823. Lyme Regis. Walk to the shore."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Mary Anning, digging a sea dragon out of the cliff."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the shore, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.4"));
			Stage.Objective = FString(TEXT("Work out which fossil the Squad wants to smash. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Mary. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.7"));
			Stage.Objective = FString(TEXT("Hold the plesiosaur's neck steady while she frees the last bone. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H17B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Mary lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_DOWNE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Book, 1859"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Down House"));
		Quest.Summary = FString(TEXT("The Death Squad wants Charles Darwin's Origin manuscript destroyed before it is published. Save him \u2014 and the book."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the study (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Place the 3 steps of the theory in order")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: the Origin is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H18"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.1"));
			Stage.Objective = FString(TEXT("1859. Down House, Kent. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Charles Darwin, finishing the book he waited twenty years to write."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the theory. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Darwin. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.7"));
			Stage.Objective = FString(TEXT("Hold the manuscript up while he checks the last page. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H18B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Darwin lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_CAMBRIDGE1687"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Proof, 1687"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Cambridge"));
		Quest.Summary = FString(TEXT("The Death Squad wants Isaac Newton's Principia manuscript destroyed before Halley can print it. Save him \u2014 and the proof."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the college (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each observation to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Newton's Principia is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H19"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.1"));
			Stage.Objective = FString(TEXT("1687. Cambridge. Walk to the college."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Isaac Newton, proving that the heavens and the Earth obey one law."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the college, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.4"));
			Stage.Objective = FString(TEXT("Work out what each thing Newton watched proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Newton. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.7"));
			Stage.Objective = FString(TEXT("Hold the Principia page up while he checks the last figure. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H19B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Newton lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_COMBAHEE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Lantern, 1863"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Combahee River"));
		Quest.Summary = FString(TEXT("The Death Squad wants Harriet Tubman's landing betrayed and the guide killed before the boats move. Save her \u2014 and the raid. The raid is hers, not Josh's."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the river (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the landing the boats can use")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: a lantern from the Combahee is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H20"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.1"));
			Stage.Objective = FString(TEXT("1863. Combahee River, South Carolina. Walk to the river."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Harriet Tubman, scouting the landing for the boats."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the river, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.4"));
			Stage.Objective = FString(TEXT("Work out which landing the boats can use. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Harriet. Stop him \u2014 directly, or by distraction. The raid is hers."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.7"));
			Stage.Objective = FString(TEXT("Hold the lantern up while she signals the boats. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H20B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Harriet lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_FROMBORK"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Book, 1543"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Frombork"));
		Quest.Summary = FString(TEXT("The Death Squad wants Nicolaus Copernicus's De revolutionibus manuscript destroyed before it is printed. Save him \u2014 and the book."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the study (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each observation of the sky to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Copernicus's De revolutionibus is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H21"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.1"));
			Stage.Objective = FString(TEXT("1543. Frombork. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Nicolaus Copernicus, finishing the book that moves the Earth."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.4"));
			Stage.Objective = FString(TEXT("Work out what each observation of the sky proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Copernicus. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.7"));
			Stage.Objective = FString(TEXT("Hold the manuscript up while he finishes the last figure. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H21B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Copernicus lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_BRNO"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Peas, 1865"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Brno"));
		Quest.Summary = FString(TEXT("The Death Squad wants Gregor Mendel's pea records burned before he reads them to the Natural History Society in 1865. Save him \u2014 and the ratio."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the garden (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the work \u2014 cross, count, work out the ratio")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Mendel's paper is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H22"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.1"));
			Stage.Objective = FString(TEXT("1865. Brno. Walk to the garden."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Gregor Mendel, counting peas in the monastery garden."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the garden, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the work \u2014 cross, count, work out the ratio."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Mendel. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.7"));
			Stage.Objective = FString(TEXT("Hold the notebook up while he finishes the last tally. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H22B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Mendel lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PARIS1885"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Vaccine, 1885"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Paris"));
		Quest.Summary = FString(TEXT("The Death Squad wants Louis Pasteur's rabies vaccine destroyed the night before the first inoculation, July 6, 1885. Save him \u2014 and the vial. The boy is never their target."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the laboratory (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the vial that is the vaccine")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Pasteur's rabies vaccine is in the Lakemont clinic"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H23"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.1"));
			Stage.Objective = FString(TEXT("1885. Paris. Walk to the lab."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Louis Pasteur, holding the vaccine no one has ever tried."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the laboratory, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.4"));
			Stage.Objective = FString(TEXT("Work out which vial is the vaccine. Pick it."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Pasteur. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.7"));
			Stage.Objective = FString(TEXT("Hold the vial up while he labels it for the morning. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H23B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Pasteur lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_GOMBE"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Tool, 1960"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Gombe"));
		Quest.Summary = FString(TEXT("The Death Squad wants Jane Goodall's field notes destroyed before David Greybeard is seen fishing for termites, November 4, 1960. Save her \u2014 and the notes."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the clearing (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each thing the chimps do to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Goodall's field notes are in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H24"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.1"));
			Stage.Objective = FString(TEXT("1960. Gombe. Walk to the forest."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Jane Goodall, watching a chimpanzee fish for termites with a blade of grass."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the clearing, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.4"));
			Stage.Objective = FString(TEXT("Work out what each thing the chimps do proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Jane. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.7"));
			Stage.Objective = FString(TEXT("Hold the grass blade up while David Greybeard fishes for termites. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H24B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Jane lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_SILVERSPRING"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Silence, 1962"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Silver Spring"));
		Quest.Summary = FString(TEXT("The Death Squad wants Rachel Carson's Silent Spring manuscript destroyed before it is published, September 27, 1962. Save her \u2014 and the book."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the study (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the work \u2014 count, trace, write")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Carson's Silent Spring is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H25"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.1"));
			Stage.Objective = FString(TEXT("1962. Silver Spring. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Rachel Carson, writing the book about the silence."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the work \u2014 count, trace, write."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Rachel. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.7"));
			Stage.Objective = FString(TEXT("Hold the manuscript up while she finishes the last page. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H25B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Rachel lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_ALEXANDRIA300"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Elements, c. 300 BCE"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Alexandria"));
		Quest.Summary = FString(TEXT("The Death Squad wants Euclid's Elements scroll destroyed before it is copied. Save him \u2014 and the book."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the library (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each axiom to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Euclid's Elements is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H26"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.1"));
			Stage.Objective = FString(TEXT("c. 300 BCE. Alexandria. Walk to the library."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Euclid, writing the book that proves the world."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the library, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.4"));
			Stage.Objective = FString(TEXT("Work out what each axiom proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Euclid. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.7"));
			Stage.Objective = FString(TEXT("Hold the scroll up while he finishes the last proposition. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H26B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Euclid lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_CROTON"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Theorem, c. 530 BCE"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Croton"));
		Quest.Summary = FString(TEXT("The Death Squad wants Pythagoras's theorem tablet destroyed before it is copied. Save him \u2014 and the tablet."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the school (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each number to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Pythagoras's theorem is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H27"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.1"));
			Stage.Objective = FString(TEXT("c. 530 BCE. Croton. Walk to the school."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Pythagoras, drawing triangles in the sand."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the school, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.4"));
			Stage.Objective = FString(TEXT("Work out what each number proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Pythagoras. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.7"));
			Stage.Objective = FString(TEXT("Hold the tablet up while he finishes the last figure. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H27B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Pythagoras lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LONDON1928"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Mould, 1928"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 London"));
		Quest.Summary = FString(TEXT("The Death Squad wants Alexander Fleming's penicillin plate destroyed before it is photographed, September 1928. Save him \u2014 and the plate."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the laboratory (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the plate that is the discovery")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Fleming's penicillin plate is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H28"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.1"));
			Stage.Objective = FString(TEXT("1928. London. Walk to the lab."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Alexander Fleming, staring at a mouldy plate."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.4"));
			Stage.Objective = FString(TEXT("Pick the plate that is the discovery. One plate is the right one."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Fleming. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.7"));
			Stage.Objective = FString(TEXT("Hold the plate up while he photographs the clear ring. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H28B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Fleming lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PITTSBURGH"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Vaccine, 1955"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Pittsburgh"));
		Quest.Summary = FString(TEXT("The Death Squad wants Jonas Salk's polio vaccine vials destroyed before the trial results are announced, April 12, 1955. Save him \u2014 and the vaccine."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the laboratory (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the work \u2014 grow, kill, test")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Salk's polio vaccine is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H29"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.1"));
			Stage.Objective = FString(TEXT("1955. Pittsburgh. Walk to the lab."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Jonas Salk, counting the vials that could end polio."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the trial, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the work \u2014 grow, kill, test."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Salk. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.7"));
			Stage.Objective = FString(TEXT("Hold the vials up while he finishes the last label. Do not drop them."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H29B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Salk lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LONDON1953"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Photograph, 1953"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 London"));
		Quest.Summary = FString(TEXT("The Death Squad wants Rosalind Franklin's Photo 51 destroyed before it is read, 1953. Save her \u2014 and the photograph."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the darkroom (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the photograph that is the discovery")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Franklin's Photo 51 is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H30"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.1"));
			Stage.Objective = FString(TEXT("1953. London. Walk to the darkroom."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Rosalind Franklin, reading the photograph that shows the helix."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the darkroom, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.4"));
			Stage.Objective = FString(TEXT("Pick the photograph that is the discovery. One photograph is the right one."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Franklin. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.7"));
			Stage.Objective = FString(TEXT("Hold the photograph up while she finishes the last measurement. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H30B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Franklin lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_BOSTON1876"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Call, 1876"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Boston"));
		Quest.Summary = FString(TEXT("The Death Squad wants Alexander Graham Bell's telephone destroyed before the first intelligible call, March 10, 1876. Save him \u2014 and the receiver."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the workshop (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each part of the telephone to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Bell's notebook is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H31"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.1"));
			Stage.Objective = FString(TEXT("1876. Boston. Walk to the workshop."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Bell, speaking into a box of wire."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.4"));
			Stage.Objective = FString(TEXT("Work out what each part of the telephone proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Bell. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.7"));
			Stage.Objective = FString(TEXT("Hold the receiver up while he finishes the call. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H31B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Bell lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_MENLOPARK1879"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Light, 1879"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Menlo Park"));
		Quest.Summary = FString(TEXT("The Death Squad wants Thomas Edison's incandescent lamp destroyed before it burns thirteen and a half hours, October 1879. Save him \u2014 and the bulb."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the laboratory (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the filament that lasts")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Edison's bulb is in the Lakemont museum"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H32"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.1"));
			Stage.Objective = FString(TEXT("1879. Menlo Park. Walk to the laboratory."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Edison, watching a thread of cotton glow."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.4"));
			Stage.Objective = FString(TEXT("Pick the filament that lasts. One filament is the right one."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Edison. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.7"));
			Stage.Objective = FString(TEXT("Hold the bulb up while it burns. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H32B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Edison lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_KITTYHAWK1903"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Flight, 1903"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Kitty Hawk"));
		Quest.Summary = FString(TEXT("The Death Squad wants the Wright brothers' Flyer destroyed before the first powered flight, December 17, 1903. Save them \u2014 and the machine."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the dunes (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the flight \u2014 launch, control, land")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: the Wrights' photograph is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H33"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.1"));
			Stage.Objective = FString(TEXT("1903. Kitty Hawk. Walk to the dunes."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: the Wright brothers, running a flying machine down a rail."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the dunes, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the flight. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward the Wrights. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.7"));
			Stage.Objective = FString(TEXT("Hold the propeller up while they bolt it on. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H33B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. The Wrights live \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_HARBOURGRACE1932"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Crossing, 1932"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Harbour Grace"));
		Quest.Summary = FString(TEXT("The Death Squad wants Amelia Earhart's Vega destroyed before the solo Atlantic crossing, May 20, 1932. Save her \u2014 and the aeroplane."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the field (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each part of the crossing to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Earhart's logbook is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H34"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.1"));
			Stage.Objective = FString(TEXT("1932. Harbour Grace. Walk to the field."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Earhart, climbing into a red aeroplane."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the field, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.4"));
			Stage.Objective = FString(TEXT("Work out what each part of the crossing proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Earhart. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.7"));
			Stage.Objective = FString(TEXT("Hold the logbook up while she checks the course. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H34B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Earhart lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_MOON1969"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Step, 1969"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 the Moon"));
		Quest.Summary = FString(TEXT("The Death Squad wants Apollo 11's Eagle destroyed before the first Moon landing, July 20, 1969. Save him \u2014 and the step."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the surface (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the landing \u2014 descend, land, step")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Armstrong's flight plan is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H35"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.1"));
			Stage.Objective = FString(TEXT("1969. The Moon. Walk to the Eagle."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Armstrong, standing on the ladder of the Eagle."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the surface, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the landing. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Armstrong. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.7"));
			Stage.Objective = FString(TEXT("Hold the flight plan up while he reads the descent. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H35B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Armstrong lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_NEWYORK1888"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Current, 1888"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 New York"));
		Quest.Summary = FString(TEXT("The Death Squad wants Nikola Tesla's induction motor destroyed before the AIEE lecture, May 16, 1888. Save him \u2014 and the motor."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the workshop (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each part of the motor to what it proves")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Tesla's patent is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H36"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.1"));
			Stage.Objective = FString(TEXT("1888. New York. Walk to the workshop."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Tesla, watching a motor turn with no commutator."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the workshop, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.4"));
			Stage.Objective = FString(TEXT("Work out what each part of the motor proves. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Tesla. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.7"));
			Stage.Objective = FString(TEXT("Hold the motor up while he finishes the lecture. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H36B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Tesla lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_LONDON1837"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Engine, 1837"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 London"));
		Quest.Summary = FString(TEXT("The Death Squad wants Charles Babbage's Analytical Engine plans destroyed before the Engine is described, 1837. Save him \u2014 and the plans."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the study (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the Engine \u2014 store, mill, cards")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Babbage's plans are in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H37"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.1"));
			Stage.Objective = FString(TEXT("1837. London. Walk to the study."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Babbage, drawing a machine that eats its own tail."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the study, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the Engine. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Babbage. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.7"));
			Stage.Objective = FString(TEXT("Hold the plans up while he finishes the drawing. Do not drop them."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H37B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Babbage lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PHILADELPHIA1952"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Compiler, 1952"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Philadelphia"));
		Quest.Summary = FString(TEXT("The Death Squad wants Grace Hopper's A-0 compiler tapes erased before the first compiler runs, 1952. Save her \u2014 and the tape."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the laboratory (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Pick the tape that compiles")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Hopper's tape is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H38"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.1"));
			Stage.Objective = FString(TEXT("1952. Philadelphia. Walk to the laboratory."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Hopper, teaching a machine to call its own subroutines."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the laboratory, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.4"));
			Stage.Objective = FString(TEXT("Pick the tape that compiles. One tape is the right one."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Hopper. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.7"));
			Stage.Objective = FString(TEXT("Hold the tape up while she runs the compiler. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H38B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Hopper lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_PARIS1829"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Dots, 1829"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Paris"));
		Quest.Summary = FString(TEXT("The Death Squad wants Louis Braille's book destroyed before the six-dot system is published, 1829. Save him \u2014 and the book."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the institute (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Link each dot pattern to what it reads")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Braille's book is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H39"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.1"));
			Stage.Objective = FString(TEXT("1829. Paris. Walk to the institute."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Braille, punching six dots into paper with an awl."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the institute, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.4"));
			Stage.Objective = FString(TEXT("Work out what each dot pattern reads. Link them."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Braille. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.7"));
			Stage.Objective = FString(TEXT("Hold the book up while he finishes the page. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H39B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Braille lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	{
		FEchoQuestSpec Quest;
		Quest.QuestId = FName(TEXT("Q_HIST_CANAVERAL1983"));
		Quest.Chain = FName(TEXT("Historic"));
		Quest.Name = FString(TEXT("The Launch, 1983"));
		Quest.Giver = FString(TEXT("Field rig, ch. 13b \u2014 Cape Canaveral"));
		Quest.Summary = FString(TEXT("The Death Squad wants Sally Ride's launch checklist lost before STS-7 leaves the pad, June 18, 1983. Save her \u2014 and the checklist."));
		Quest.AvailableIn.Add(FName(TEXT("S3")));
		Quest.AvailableIn.Add(FName(TEXT("S3a")));
		Quest.AvailableIn.Add(FName(TEXT("S4")));
		Quest.Objectives.Add(FString(TEXT("Read the pad (3 flickers)")));
		Quest.Objectives.Add(FString(TEXT("Work out the order of the flight \u2014 deploy, retrieve, land")));
		Quest.Objectives.Add(FString(TEXT("Stop the agent \u2014 intervene, or distract him")));
		Quest.Reward = FString(TEXT("Micro-ripple: Ride's checklist is in the Lakemont library"));
		Quest.ExpiresNote = FString(TEXT("Never erased \u2014 the past is outside the timeline."));
		Quest.ScripPayout = 0;
		Quest.HistoricChapter = FName(TEXT("H40"));
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.1"));
			Stage.Objective = FString(TEXT("1983. Cape Canaveral. Walk to the pad."));
			Stage.Mechanic = FString(TEXT("objective"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.2"));
			Stage.Objective = FString(TEXT("Timeline Sight: Ride, checking a list before the first American woman ever flies."));
			Stage.Mechanic = FString(TEXT("sight"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.3"));
			Stage.Objective = FString(TEXT("Timeline Sight shows three flickers \u2014 the pad, in pieces. Find all three."));
			Stage.Mechanic = FString(TEXT("checklist"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.4"));
			Stage.Objective = FString(TEXT("Work out the order of the flight. Place the steps."));
			Stage.Mechanic = FString(TEXT("puzzle"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.5"));
			Stage.Objective = FString(TEXT("The agent moves toward Ride. Stop him \u2014 directly, or by distraction."));
			Stage.Mechanic = FString(TEXT("dialogue"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.6"));
			Stage.Objective = FString(TEXT("Do not be seen. Watch where the agent goes."));
			Stage.Mechanic = FString(TEXT("stealth"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.7"));
			Stage.Objective = FString(TEXT("Hold the checklist up while she reads the launch. Do not drop it."));
			Stage.Mechanic = FString(TEXT("hold"));
			Quest.StageBeats.Add(Stage);
		}
		{
			FEchoQuestStageBeat Stage;
			Stage.BeatId = FName(TEXT("H40B.8"));
			Stage.Objective = FString(TEXT("The portal pulls you home. Ride lives \u2014 a micro-ripple, not a rewrite."));
			Stage.Mechanic = FString(TEXT("shift"));
			Quest.StageBeats.Add(Stage);
		}
		Quests.Add(Quest.QuestId, Quest);
	}
	return Quests;
}
