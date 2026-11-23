// Set-piece data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// Mirrors the Python directors: 16 pieces (97 events) + 16 rails
// (setpieces.py PIECES + CAMERA_RAILS + convoy chase).

#include "EchoSetPieceData.h"

const TMap<FName, FEchoSetPieceSpec>& FEchoSetPieceData::GetPieces()
{
	static TMap<FName, FEchoSetPieceSpec> Pieces = BuildPieces();
	return Pieces;
}

const FEchoSetPieceSpec* FEchoSetPieceData::FindPiece(FName PieceId)
{
	return GetPieces().Find(PieceId);
}

const FEchoSetPieceSpec* FEchoSetPieceData::FindPieceForBeat(FName BeatId)
{
	for (const auto& Pair : GetPieces())
	{
		if (Pair.Value.Beat == BeatId)
		{
			return &Pair.Value;
		}
	}
	return nullptr;
}

const TMap<FName, FEchoCameraRail>& FEchoSetPieceData::GetRails()
{
	static TMap<FName, FEchoCameraRail> Rails = BuildRails();
	return Rails;
}

const FEchoCameraRail* FEchoSetPieceData::FindRail(FName RailId)
{
	return GetRails().Find(RailId);
}

const TArray<FVector>& FEchoSetPieceData::GetConvoyRoute()
{
	static TArray<FVector> Route = BuildConvoyRoute();
	return Route;
}

const TArray<FName>& FEchoSetPieceData::GetConvoyPhases()
{
	static TArray<FName> Phases = BuildConvoyPhases();
	return Phases;
}

TMap<FName, FEchoSetPieceSpec> FEchoSetPieceData::BuildPieces()
{
	TMap<FName, FEchoSetPieceSpec> Pieces;
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("alexandria_proof"));
		Piece.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Piece.Beat = FName(TEXT("H26B.4"));
		Piece.FailCondition = FString(TEXT("spotted by the Squad's agent"));
		Piece.FailReset = FString(TEXT("reset to the H26B.4 checkpoint, back behind the scroll shelf"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the proof"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("alexandria_proof_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the axioms, in order"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("a stylus, a scroll, the agent's footsteps between the shelves"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the proof"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.4"));
			Event.ShakeStrength = 0.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: library lamp up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("LibraryLamp"));
			Event.LightMultiplier = 1.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Euclid: 'A proof, once written, cannot be unwritten.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The proof is the reason the Squad is here — and the reason Josh stays hidden."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("bridge_van"));
		Piece.MapName = FName(TEXT("L_Josh_FAR"));
		Piece.Beat = FName(TEXT("J12.1"));
		Piece.FailCondition = FString(TEXT("spotted by the patrol"));
		Piece.FailReset = FString(TEXT("reset to the J12.1 checkpoint, back under the bridge"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the snowy bridge"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("far_bridge_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("headlights in the snow"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("VanHeadlights"));
			Event.LightMultiplier = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("the van stops"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("brakes in the snow, engine idle"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.0f;
			Event.Label = FString(TEXT("slow motion on the doors"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("the doors open"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("snow falls off the van doors as they slide open"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Dylan: 'Get in. Now.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The van is warm. The bridge is not."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("campus_siege"));
		Piece.MapName = FName(TEXT("L_Josh_Campus"));
		Piece.Beat = FName(TEXT("J17.1"));
		Piece.FailCondition = FString(TEXT("caught in the open"));
		Piece.FailReset = FString(TEXT("reset to the J17.1 checkpoint, back behind the bench"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the lab door"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("campus_lab_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the door comes down"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("lab door panel breaks, glass, dust"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the breach"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.6"));
			Event.ShakeStrength = 0.6f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: lab glow up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("LabGlow"));
			Event.LightMultiplier = 1.6f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Rivers: 'I caused all of this.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("He remembers. Finally, he remembers."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("chicago_raid"));
		Piece.MapName = FName(TEXT("L_Josh_Riverside"));
		Piece.Beat = FName(TEXT("J08.1"));
		Piece.FailCondition = FString(TEXT(""));
		Piece.FailReset = FString(TEXT(""));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("stack on the door"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("chicago_raid_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the door comes down"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("ChicagoFlatWall door panel breaks, dust"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the entry"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.0f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.5"));
			Event.ShakeStrength = 0.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.0f;
			Event.Label = FString(TEXT("squad leader: 'Clear.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The apartment is quiet. Too quiet."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("convoy_ram"));
		Piece.MapName = FName(TEXT("L_Josh_Riverside"));
		Piece.Beat = FName(TEXT("J10.2"));
		Piece.FailCondition = FString(TEXT(""));
		Piece.FailReset = FString(TEXT(""));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("the ram car closes"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("convoy_chase_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("impact"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.8"));
			Event.ShakeStrength = 0.8f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.5f;
			Event.Label = FString(TEXT("PIT — slow motion"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.2, 2.0)"));
			Event.SlowmoFactor = 0.20f;
			Event.SlowmoSeconds = 2.0f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("the escort flips"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("RamCar flips, slow motion, convoy keeps moving"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.0f;
			Event.Label = FString(TEXT("helicopter overhead"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("rotor wash, then the radio"));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("courthouse_swap"));
		Piece.MapName = FName(TEXT("L_Trial5_Courthouse1980s"));
		Piece.Beat = FName(TEXT("T5B.3"));
		Piece.FailCondition = FString(TEXT("the clerk turns"));
		Piece.FailReset = FString(TEXT("reset to the T5B.3 checkpoint, back behind the archive shelf"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the archive"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("courthouse_swap_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the ruling, on the desk"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("paper, a pen, the clerk's footsteps in the hall"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the swap"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.4"));
			Event.ShakeStrength = 0.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: desk lamp up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("CourthouseLamp"));
			Event.LightMultiplier = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Rivers: 'Both copies. Or it does not work.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The decree will go through, and no one will know why it did not stop."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("gombe_mound"));
		Piece.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Piece.Beat = FName(TEXT("H24B.4"));
		Piece.FailCondition = FString(TEXT("spotted by the Squad's agent"));
		Piece.FailReset = FString(TEXT("reset to the H24B.4 checkpoint, back behind the trees"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the clearing"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("gombe_mound_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("termites in the mound"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("termites, leaves, a chimpanzee fishing with a blade of grass"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the tool"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("the agent moves"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.5"));
			Event.ShakeStrength = 0.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: forest dusk up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("ForestDusk"));
			Event.LightMultiplier = 1.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Jane: 'He made a tool.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The tool is the reason the Squad is here — and the reason Josh stays hidden."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("hub_window"));
		Piece.MapName = FName(TEXT("L_Hub_Lakemont"));
		Piece.Beat = FName(TEXT("Q_S4_WINDOW.B3"));
		Piece.FailCondition = FString(TEXT("the light goes out"));
		Piece.FailReset = FString(TEXT("reset to the Q_S4_WINDOW.B3 checkpoint, back at the ruined window"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the window"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("hub_window_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the window, before"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("a woman, a letter, a meal — the before, through the glass"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the sight"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.3"));
			Event.ShakeStrength = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: window lamp up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("WindowLamp"));
			Event.LightMultiplier = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Josh: 'She is still there. In the before, she is still there.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("Looking only. Nobody is rescued, nothing is saved — the window shows, it does not give."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("lab_portal"));
		Piece.MapName = FName(TEXT("L_Intro_Lab"));
		Piece.Beat = FName(TEXT("S01"));
		Piece.FailCondition = FString(TEXT("surge overload"));
		Piece.FailReset = FString(TEXT("reset to the S01 checkpoint, the ring cools"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the lab ring"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("lab_portal_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the ring charges"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("portal hum rising, cables buzzing"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("paper tears around the ring"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("the air tears like paper around the ring (RIPPLE_LOOK)"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.0f;
			Event.Label = FString(TEXT("slow motion as the portal opens"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.3, 2.0)"));
			Event.SlowmoFactor = 0.30f;
			Event.SlowmoSeconds = 2.0f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.0f;
			Event.Label = FString(TEXT("light: portal core up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("PortalCore"));
			Event.LightMultiplier = 2.0f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 6.0f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.5"));
			Event.ShakeStrength = 0.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 7.0f;
			Event.Label = FString(TEXT("Rivers: 'Time is like paper.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The portal holds. For the first time, it holds."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("ledger_hold"));
		Piece.MapName = FName(TEXT("L_Rivers_Office"));
		Piece.Beat = FName(TEXT("RV7B.4"));
		Piece.FailCondition = FString(TEXT("the phone rings"));
		Piece.FailReset = FString(TEXT("reset to the RV7B.4 checkpoint, back at the desk"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the desk"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("ledger_hold_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the files, in a stack"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("paper, rain on the window, the city below"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the roster"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.3"));
			Event.ShakeStrength = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: desk lamp up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("OfficeNight"));
			Event.LightMultiplier = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Rivers: 'The names are the file that matters.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The roster is set aside. Burned, or kept — either way, he said it out loud."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("moon_step"));
		Piece.MapName = FName(TEXT("L_Historic_Moon1969"));
		Piece.Beat = FName(TEXT("H35B.7"));
		Piece.FailCondition = FString(TEXT("spotted by the Squad's agent"));
		Piece.FailReset = FString(TEXT("reset to the H35B.7 checkpoint, back behind the Eagle leg"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the ladder"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("moon_step_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the boot, on the rung"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("a boot on a ladder, radio static, Houston in his ear"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the step"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.3"));
			Event.ShakeStrength = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: moon sun up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("MoonSun"));
			Event.LightMultiplier = 1.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Armstrong: 'One small step for man.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The dust holds the print. The world is watching."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("press_run"));
		Piece.MapName = FName(TEXT("L_Hub_Lakemont"));
		Piece.Beat = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Piece.FailCondition = FString(TEXT("the Squad van passes"));
		Piece.FailReset = FString(TEXT("reset to the Q_S3_APPRENTICE.B3 checkpoint, back at the type case"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the press"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("press_run_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the type, set"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("type in the case, ink on the rollers, the press turning"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the first sheet"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.3"));
			Event.ShakeStrength = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: press lamp up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("PressLamp"));
			Event.LightMultiplier = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Apprentice: 'Squad posters by day. Ours by night.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The sheet comes off the press. FAR's words, in Squad ink."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("robbery_ambush"));
		Piece.MapName = FName(TEXT("L_Josh_Riverside"));
		Piece.Beat = FName(TEXT("J08.7"));
		Piece.FailCondition = FString(TEXT(""));
		Piece.FailReset = FString(TEXT(""));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the dark house"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("robbery_ambush_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("a floorboard"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("floorboard creak, then nothing"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("Rivers moves"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.0f;
			Event.Label = FString(TEXT("light: porch lamp on"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("HousePorchLamp"));
			Event.LightMultiplier = 1.6f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.0f;
			Event.Label = FString(TEXT("Isabella's car in the drive"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("She comes home. She takes her medicine. She lives."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("severed_line"));
		Piece.MapName = FName(TEXT("L_Josh_Riverside"));
		Piece.Beat = FName(TEXT("J11B.7"));
		Piece.FailCondition = FString(TEXT(""));
		Piece.FailReset = FString(TEXT(""));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("the tear reaches the station"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("track tears ahead of the platform, paper-tear ripple"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("chase camera on the rail"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("severed_line_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("the platform shreds"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("StationPlatform prop shreds into 40 pieces (RIPPLE_LOOK)"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.0f;
			Event.Label = FString(TEXT("slow motion as the roof goes"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.25, 2.0)"));
			Event.SlowmoFactor = 0.25f;
			Event.SlowmoSeconds = 2.0f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.0f;
			Event.Label = FString(TEXT("the roof collapses"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("station roof folds, dust, no fire"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 6.0f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.6"));
			Event.ShakeStrength = 0.6f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 7.0f;
			Event.Label = FString(TEXT("the line is gone"));
			Event.Kind = FName(TEXT("destruction"));
			Event.Detail = FString(TEXT("ElevatedTrack behind the station dissolves"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 8.0f;
			Event.Label = FString(TEXT("light drops"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("TrainSparks"));
			Event.LightMultiplier = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 9.0f;
			Event.Label = FString(TEXT("Josh: 'It is gone. All of it.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("Josh, on solid ground that was not there a minute ago"));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("trial1_lock"));
		Piece.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		Piece.Beat = FName(TEXT("B06"));
		Piece.FailCondition = FString(TEXT("the lock jams"));
		Piece.FailReset = FString(TEXT("reset to the B06 checkpoint, the door stays shut"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the door"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("trial1_lock_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the pick, in the lock"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("a pick, a tumbler, Tyler and John breathing behind you"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the click"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.3"));
			Event.ShakeStrength = 0.3f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: bare bulb up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("AlleyMoon"));
			Event.LightMultiplier = 1.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Rivers: 'Click. We are in.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("The door opens. The bodega is dark, and the stairs are down."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	{
		FEchoSetPieceSpec Piece;
		Piece.PieceId = FName(TEXT("wright_liftoff"));
		Piece.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Piece.Beat = FName(TEXT("H33B.7"));
		Piece.FailCondition = FString(TEXT("the wind drops"));
		Piece.FailReset = FString(TEXT("reset to the H33B.7 checkpoint, back on the dunes"));
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 0.0f;
			Event.Label = FString(TEXT("hold on the rail"));
			Event.Kind = FName(TEXT("camera"));
			Event.Detail = FString(TEXT("wright_liftoff_cam"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 1.0f;
			Event.Label = FString(TEXT("the Flyer rolls"));
			Event.Kind = FName(TEXT("sound"));
			Event.Detail = FString(TEXT("the rail, the wind, the propeller turning"));
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 2.0f;
			Event.Label = FString(TEXT("slow motion on the liftoff"));
			Event.Kind = FName(TEXT("slowmo"));
			Event.Detail = FString(TEXT("(0.4, 1.5)"));
			Event.SlowmoFactor = 0.40f;
			Event.SlowmoSeconds = 1.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 3.5f;
			Event.Label = FString(TEXT("shake"));
			Event.Kind = FName(TEXT("shake"));
			Event.Detail = FString(TEXT("0.5"));
			Event.ShakeStrength = 0.5f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 4.5f;
			Event.Label = FString(TEXT("light: dune sun up"));
			Event.Kind = FName(TEXT("light"));
			Event.Detail = FString(TEXT("DuneSun"));
			Event.LightMultiplier = 1.4f;
			Piece.Events.Add(Event);
		}
		{
			FEchoSetPieceEvent Event;
			Event.TimeSeconds = 5.5f;
			Event.Label = FString(TEXT("Wilbur: 'She flies. She actually flies.'"));
			Event.Kind = FName(TEXT("dialogue"));
			Event.Detail = FString(TEXT("Twelve seconds, and the photograph will say so."));
			Piece.Events.Add(Event);
		}
		Pieces.Add(Piece.PieceId, Piece);
	}
	return Pieces;
}

TMap<FName, FEchoCameraRail> FEchoSetPieceData::BuildRails()
{
	TMap<FName, FEchoCameraRail> Rails;
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("alexandria_proof_cam"));
		Rail.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Rail.Waypoints.Add(FVector(0, 300, 400));
		Rail.Waypoints.Add(FVector(1000, 300, 400));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("campus_lab_cam"));
		Rail.MapName = FName(TEXT("L_Josh_Campus"));
		Rail.Waypoints.Add(FVector(2000, -500, 300));
		Rail.Waypoints.Add(FVector(2300, -200, 300));
		Rail.Waypoints.Add(FVector(2500, 0, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("chicago_raid_cam"));
		Rail.MapName = FName(TEXT("L_Josh_Riverside"));
		Rail.Waypoints.Add(FVector(2200, -2800, 300));
		Rail.Waypoints.Add(FVector(2500, -2800, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("convoy_chase_cam"));
		Rail.MapName = FName(TEXT("L_Josh_Riverside"));
		Rail.Waypoints.Add(FVector(0, -1400, 300));
		Rail.Waypoints.Add(FVector(500, -1400, 300));
		Rail.Waypoints.Add(FVector(1000, -1400, 300));
		Rail.Waypoints.Add(FVector(1500, -1400, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("courthouse_swap_cam"));
		Rail.MapName = FName(TEXT("L_Trial5_Courthouse1980s"));
		Rail.Waypoints.Add(FVector(0, -1200, 300));
		Rail.Waypoints.Add(FVector(500, -1200, 300));
		Rail.Waypoints.Add(FVector(1000, -1200, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("far_bridge_cam"));
		Rail.MapName = FName(TEXT("L_Josh_FAR"));
		Rail.Waypoints.Add(FVector(-1800, -1200, 300));
		Rail.Waypoints.Add(FVector(-1500, -1000, 300));
		Rail.Waypoints.Add(FVector(-1200, -800, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("gombe_mound_cam"));
		Rail.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Rail.Waypoints.Add(FVector(0, -1500, 400));
		Rail.Waypoints.Add(FVector(1000, -1500, 400));
		Rail.Waypoints.Add(FVector(2000, -1500, 400));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("hub_window_cam"));
		Rail.MapName = FName(TEXT("L_Hub_Lakemont"));
		Rail.Waypoints.Add(FVector(-2000, 2000, 300));
		Rail.Waypoints.Add(FVector(-1800, 2200, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("lab_portal_cam"));
		Rail.MapName = FName(TEXT("L_Intro_Lab"));
		Rail.Waypoints.Add(FVector(0, 0, 300));
		Rail.Waypoints.Add(FVector(1000, 0, 300));
		Rail.Waypoints.Add(FVector(2000, 0, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("ledger_hold_cam"));
		Rail.MapName = FName(TEXT("L_Rivers_Office"));
		Rail.Waypoints.Add(FVector(-1800, 0, 300));
		Rail.Waypoints.Add(FVector(-1000, 0, 300));
		Rail.Waypoints.Add(FVector(0, 0, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("moon_step_cam"));
		Rail.MapName = FName(TEXT("L_Historic_Moon1969"));
		Rail.Waypoints.Add(FVector(0, 300, 300));
		Rail.Waypoints.Add(FVector(500, 300, 300));
		Rail.Waypoints.Add(FVector(1000, 300, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("press_run_cam"));
		Rail.MapName = FName(TEXT("L_Hub_Lakemont"));
		Rail.Waypoints.Add(FVector(0, 2200, 300));
		Rail.Waypoints.Add(FVector(300, 2200, 300));
		Rail.Waypoints.Add(FVector(500, 2200, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("robbery_ambush_cam"));
		Rail.MapName = FName(TEXT("L_Josh_Riverside"));
		Rail.Waypoints.Add(FVector(-2800, -1800, 300));
		Rail.Waypoints.Add(FVector(-2500, -1800, 250));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("severed_line_cam"));
		Rail.MapName = FName(TEXT("L_Josh_Riverside"));
		Rail.Waypoints.Add(FVector(0, -2400, 400));
		Rail.Waypoints.Add(FVector(1000, -2400, 400));
		Rail.Waypoints.Add(FVector(2000, -2400, 400));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("trial1_lock_cam"));
		Rail.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		Rail.Waypoints.Add(FVector(1800, -700, 300));
		Rail.Waypoints.Add(FVector(2010, -700, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	{
		FEchoCameraRail Rail;
		Rail.RailId = FName(TEXT("wright_liftoff_cam"));
		Rail.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Rail.Waypoints.Add(FVector(0, 300, 300));
		Rail.Waypoints.Add(FVector(500, 300, 300));
		Rail.Waypoints.Add(FVector(1000, 300, 300));
		Rails.Add(Rail.RailId, Rail);
	}
	return Rails;
}

TArray<FVector> FEchoSetPieceData::BuildConvoyRoute()
{
	TArray<FVector> Route;
	Route.Add(FVector(0, -1000, 120));
	Route.Add(FVector(500, -1000, 120));
	Route.Add(FVector(1000, -1000, 120));
	Route.Add(FVector(1500, -1000, 120));
	return Route;
}

TArray<FName> FEchoSetPieceData::BuildConvoyPhases()
{
	TArray<FName> Phases;
	Phases.Add(FName(TEXT("approach")));
	Phases.Add(FName(TEXT("ram")));
	Phases.Add(FName(TEXT("pit")));
	Phases.Add(FName(TEXT("heli")));
	Phases.Add(FName(TEXT("defib")));
	Phases.Add(FName(TEXT("gates")));
	return Phases;
}
