// Cinematic data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_cinematic_data.py
// Mirrors the Python directors: 29 sequences (121 shots) + 4 referenced
// (cinematics.py SEQUENCES + EXISTING + CINE_META).

#include "EchoCinematicData.h"

const TMap<FName, FEchoCinematicSpec>& FEchoCinematicData::GetSequences()
{
	static TMap<FName, FEchoCinematicSpec> Sequences = BuildSequences();
	return Sequences;
}

const FEchoCinematicSpec* FEchoCinematicData::FindSequence(FName SequenceId)
{
	return GetSequences().Find(SequenceId);
}

const TMap<FName, FEchoExistingSequence>& FEchoCinematicData::GetExisting()
{
	static TMap<FName, FEchoExistingSequence> Existing = BuildExisting();
	return Existing;
}

const FEchoExistingSequence* FEchoCinematicData::FindExisting(FName SequenceId)
{
	return GetExisting().Find(SequenceId);
}

TMap<FName, FEchoCinematicSpec> FEchoCinematicData::BuildSequences()
{
	TMap<FName, FEchoCinematicSpec> Sequences;
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Epilogue_Morning"));
		Sequence.MapName = FName(TEXT("L_Josh_Riverside"));
		Sequence.Chapter = FString(TEXT("E"));
		Sequence.Beat = FName(TEXT("JE.9"));
		Sequence.Mockup = FString(TEXT("none yet — the restored morning, the unveiling again"));
		Sequence.MusicCue = FName(TEXT("epilogue"));
		Sequence.SubtitleBeat = FName(TEXT("JE.9"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("morning"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(1500, 1000, 400);
			Shot.CamEnd = FVector(2000, 500, 300);
			Shot.TargetStart = FVector(2500, 0, 150);
			Shot.TargetEnd = FVector(2500, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MorningSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("street"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(2000, -800, 250);
			Shot.CamEnd = FVector(2200, -400, 220);
			Shot.TargetStart = FVector(2500, 0, 120);
			Shot.TargetEnd = FVector(2500, 0, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MorningSun 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("podium"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(2300, 400, 220);
			Shot.CamEnd = FVector(2400, 200, 200);
			Shot.TargetStart = FVector(2500, 0, 120);
			Shot.TargetEnd = FVector(2500, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("MorningSun 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("unveiling"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(2000, 800, 250);
			Shot.CamEnd = FVector(2200, 400, 220);
			Shot.TargetStart = FVector(2500, 0, 150);
			Shot.TargetEnd = FVector(2500, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MorningSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_FAR_Bridge"));
		Sequence.MapName = FName(TEXT("L_Josh_FAR"));
		Sequence.Chapter = FString(TEXT("12"));
		Sequence.Beat = FName(TEXT("J12.1"));
		Sequence.Mockup = FString(TEXT("none yet — the snowy bridge, the van, the F.A.R. pickup"));
		Sequence.MusicCue = FName(TEXT("martial"));
		Sequence.SubtitleBeat = FName(TEXT("J12.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("snow"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-1800, -1300, 300);
			Shot.CamEnd = FVector(-1600, -1100, 250);
			Shot.TargetStart = FVector(-1500, -1000, 120);
			Shot.TargetEnd = FVector(-1500, -1000, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("BridgeSnow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("bridge"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(-1700, -800, 250);
			Shot.CamEnd = FVector(-1500, -900, 220);
			Shot.TargetStart = FVector(-1500, -1000, 120);
			Shot.TargetEnd = FVector(-1500, -1000, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("BridgeSnow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("van"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(-1200, -1200, 300);
			Shot.CamEnd = FVector(-1400, -1000, 250);
			Shot.TargetStart = FVector(-1500, -1000, 120);
			Shot.TargetEnd = FVector(-1500, -1000, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("VanHeadlights 1.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("doors"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-1600, -700, 220);
			Shot.CamEnd = FVector(-1500, -900, 200);
			Shot.TargetStart = FVector(-1500, -1000, 100);
			Shot.TargetEnd = FVector(-1500, -1000, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Dylan"));
			Shot.LightingCue = FString(TEXT("VanHeadlights 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Alexandria"));
		Sequence.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H26B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Alexandria c. 300 BCE, the library (H26 arrival)"));
		Sequence.MusicCue = FName(TEXT("euclid"));
		Sequence.SubtitleBeat = FName(TEXT("H26B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("harbour"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("HarbourSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("library"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, -800, 250);
			Shot.CamEnd = FVector(1000, -400, 220);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LibraryLamp 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("proof"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, 200, 220);
			Shot.CamEnd = FVector(900, 100, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Euclid"));
			Shot.LightingCue = FString(TEXT("LibraryLamp 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("elements"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, -200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LibraryLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Boston1876"));
		Sequence.MapName = FName(TEXT("L_Historic_Boston1876"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H31B.7"));
		Sequence.Mockup = FString(TEXT("none yet — Boston 1876, the workshop (H31 hold)"));
		Sequence.MusicCue = FName(TEXT("bell"));
		Sequence.SubtitleBeat = FName(TEXT("H31B.7"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("workshop"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("WorkshopLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("transmitter"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, -800, 250);
			Shot.CamEnd = FVector(1000, -400, 220);
			Shot.TargetStart = FVector(1000, 300, 150);
			Shot.TargetEnd = FVector(1000, 300, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("WorkshopLamp 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("receiver"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, 200, 220);
			Shot.CamEnd = FVector(900, 100, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Bell"));
			Shot.LightingCue = FString(TEXT("WorkshopLamp 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("call"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, -200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("WorkshopLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Brno"));
		Sequence.MapName = FName(TEXT("L_Historic_Brno1865"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H22B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Brno 1865, the monastery garden (H22 arrival)"));
		Sequence.MusicCue = FName(TEXT("mendel"));
		Sequence.SubtitleBeat = FName(TEXT("H22B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("garden"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, 1500, 400);
			Shot.CamEnd = FVector(-1500, 1000, 300);
			Shot.TargetStart = FVector(0, 0, 100);
			Shot.TargetEnd = FVector(0, 0, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("GardenSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("beds"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("GardenSun 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("notebook"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Mendel"));
			Shot.LightingCue = FString(TEXT("GardenSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ratio"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("GardenSun 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Frombork"));
		Sequence.MapName = FName(TEXT("L_Historic_Frombork1543"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H21B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Frombork 1543, the tower study (H21 arrival)"));
		Sequence.MusicCue = FName(TEXT("copernicus"));
		Sequence.SubtitleBeat = FName(TEXT("H21B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("tower"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("TowerMoon 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("study"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, -800, 250);
			Shot.CamEnd = FVector(1000, -400, 220);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StudyCandle 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("manuscript"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, 200, 220);
			Shot.CamEnd = FVector(900, 100, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Copernicus"));
			Shot.LightingCue = FString(TEXT("StudyCandle 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("astrolabe"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, -200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StudyCandle 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Gombe"));
		Sequence.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H24B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Gombe 1960, the forest clearing (H24 arrival)"));
		Sequence.MusicCue = FName(TEXT("goodall"));
		Sequence.SubtitleBeat = FName(TEXT("H24B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("forest"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, 1500, 400);
			Shot.CamEnd = FVector(-1500, 1000, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ForestDusk 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("clearing"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, -800, 250);
			Shot.CamEnd = FVector(1000, -400, 220);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ForestDusk 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("mound"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, 200, 220);
			Shot.CamEnd = FVector(900, 100, 200);
			Shot.TargetStart = FVector(800, 0, 80);
			Shot.TargetEnd = FVector(800, 0, 80);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Jane"));
			Shot.LightingCue = FString(TEXT("ForestDusk 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("grass"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, -200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ForestDusk 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_HarbourGrace1932"));
		Sequence.MapName = FName(TEXT("L_Historic_HarbourGrace1932"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H34B.7"));
		Sequence.Mockup = FString(TEXT("none yet — Harbour Grace 1932, the field (H34 hold)"));
		Sequence.MusicCue = FName(TEXT("earhart"));
		Sequence.SubtitleBeat = FName(TEXT("H34B.7"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("field"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, 1500, 400);
			Shot.CamEnd = FVector(-1500, 1000, 300);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("FieldOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("vega"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, -800, 250);
			Shot.CamEnd = FVector(1000, -400, 220);
			Shot.TargetStart = FVector(1000, 300, 120);
			Shot.TargetEnd = FVector(1000, 300, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("FieldOvercast 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("logbook"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, 200, 220);
			Shot.CamEnd = FVector(900, 100, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Earhart"));
			Shot.LightingCue = FString(TEXT("FieldOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("takeoff"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, -200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(1000, 300, 100);
			Shot.TargetEnd = FVector(1000, 300, 100);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("FieldOvercast 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_KittyHawk1903"));
		Sequence.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H33B.7"));
		Sequence.Mockup = FString(TEXT("none yet — Kitty Hawk 1903, the dunes (H33 hold)"));
		Sequence.MusicCue = FName(TEXT("wrights"));
		Sequence.SubtitleBeat = FName(TEXT("H33B.7"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("dunes"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, 1500, 400);
			Shot.CamEnd = FVector(-1500, 1000, 300);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("DuneSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("rail"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(1000, 300, 100);
			Shot.TargetEnd = FVector(1000, 300, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("DuneSun 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("propeller"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Wright"));
			Shot.LightingCue = FString(TEXT("DuneSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("liftoff"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(1000, 300, 100);
			Shot.TargetEnd = FVector(1000, 300, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("DuneSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_MenloPark1879"));
		Sequence.MapName = FName(TEXT("L_Historic_MenloPark1879"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H32B.7"));
		Sequence.Mockup = FString(TEXT("none yet — Menlo Park 1879, the laboratory (H32 hold)"));
		Sequence.MusicCue = FName(TEXT("edison"));
		Sequence.SubtitleBeat = FName(TEXT("H32B.7"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("lab"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("bench"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(1000, 300, 120);
			Shot.TargetEnd = FVector(1000, 300, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("bulb"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Edison"));
			Shot.LightingCue = FString(TEXT("LabGlow 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("glow"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Moon1969"));
		Sequence.MapName = FName(TEXT("L_Historic_Moon1969"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H35B.7"));
		Sequence.Mockup = FString(TEXT("none yet — the Moon 1969, the surface (H35 hold)"));
		Sequence.MusicCue = FName(TEXT("armstrong"));
		Sequence.SubtitleBeat = FName(TEXT("H35B.7"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("surface"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MoonSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("eagle"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(1000, 300, 120);
			Shot.TargetEnd = FVector(1000, 300, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MoonSun 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ladder"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Armstrong"));
			Shot.LightingCue = FString(TEXT("MoonSun 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("step"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 150);
			Shot.TargetEnd = FVector(800, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MoonSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_Paris"));
		Sequence.MapName = FName(TEXT("L_Historic_Paris1885"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H23B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Paris 1885, the laboratory (H23 arrival)"));
		Sequence.MusicCue = FName(TEXT("pasteur"));
		Sequence.SubtitleBeat = FName(TEXT("H23B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("lab"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("vial"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Pasteur"));
			Shot.LightingCue = FString(TEXT("LabGlow 1.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("flask"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -400, 220);
			Shot.CamEnd = FVector(900, -100, 200);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("needle"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Historic_SilverSpring"));
		Sequence.MapName = FName(TEXT("L_Historic_SilverSpring1962"));
		Sequence.Chapter = FString(TEXT("13b"));
		Sequence.Beat = FName(TEXT("H25B.1"));
		Sequence.Mockup = FString(TEXT("none yet — Silver Spring 1962, the study (H25 arrival)"));
		Sequence.MusicCue = FName(TEXT("carson"));
		Sequence.SubtitleBeat = FName(TEXT("H25B.1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("study"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1500, 400);
			Shot.CamEnd = FVector(-1500, -1000, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StudyLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("desk"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 800, 250);
			Shot.CamEnd = FVector(1000, 400, 220);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StudyLamp 1.3"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("manuscript"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Carson"));
			Shot.LightingCue = FString(TEXT("StudyLamp 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("robin"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(600, 200, 220);
			Shot.CamEnd = FVector(800, 0, 200);
			Shot.TargetStart = FVector(800, 0, 100);
			Shot.TargetEnd = FVector(800, 0, 100);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StudyLamp 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Hub_Ferry"));
		Sequence.MapName = FName(TEXT("L_Hub_Lakemont"));
		Sequence.Chapter = FString(TEXT("7"));
		Sequence.Beat = FName(TEXT("Q_S1_FERRY.B1"));
		Sequence.Mockup = FString(TEXT("none yet — the hub after the first ripple, the river crossing"));
		Sequence.MusicCue = FName(TEXT("hope"));
		Sequence.SubtitleBeat = FName(TEXT("Q_S1_FERRY.B1"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("pier"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(1000, -2800, 400);
			Shot.CamEnd = FVector(500, -2600, 300);
			Shot.TargetStart = FVector(0, -2500, 120);
			Shot.TargetEnd = FVector(0, -2500, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("RiverDusk 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("river"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(-1000, -2000, 250);
			Shot.CamEnd = FVector(-500, -2300, 220);
			Shot.TargetStart = FVector(0, -2500, 100);
			Shot.TargetEnd = FVector(0, -2500, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("RiverDusk 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ferryman"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(200, -2200, 220);
			Shot.CamEnd = FVector(100, -2400, 200);
			Shot.TargetStart = FVector(0, -2500, 120);
			Shot.TargetEnd = FVector(0, -2500, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Ferryman"));
			Shot.LightingCue = FString(TEXT("RiverDusk 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("crossing"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-1500, -2800, 300);
			Shot.CamEnd = FVector(-800, -2600, 250);
			Shot.TargetStart = FVector(0, -2500, 100);
			Shot.TargetEnd = FVector(0, -2500, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("RiverDusk 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Hub_PressRun"));
		Sequence.MapName = FName(TEXT("L_Hub_Lakemont"));
		Sequence.Chapter = FString(TEXT("7"));
		Sequence.Beat = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Sequence.Mockup = FString(TEXT("none yet — the print shop, at night (hub quest)"));
		Sequence.MusicCue = FName(TEXT("surveillance"));
		Sequence.SubtitleBeat = FName(TEXT("Q_S3_APPRENTICE.B3"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("shop"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-1500, 1500, 400);
			Shot.CamEnd = FVector(-1000, 1800, 300);
			Shot.TargetStart = FVector(500, 2200, 120);
			Shot.TargetEnd = FVector(500, 2200, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PressLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("press"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 2800, 250);
			Shot.CamEnd = FVector(900, 2500, 220);
			Shot.TargetStart = FVector(500, 2200, 120);
			Shot.TargetEnd = FVector(500, 2200, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PressLamp 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("type"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(700, 1900, 220);
			Shot.CamEnd = FVector(600, 2100, 200);
			Shot.TargetStart = FVector(500, 2200, 120);
			Shot.TargetEnd = FVector(500, 2200, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Apprentice"));
			Shot.LightingCue = FString(TEXT("PressLamp 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("van"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(1000, 1700, 250);
			Shot.CamEnd = FVector(700, 2000, 220);
			Shot.TargetStart = FVector(700, 2000, 100);
			Shot.TargetEnd = FVector(700, 2000, 100);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PressLamp 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Intro_Board"));
		Sequence.MapName = FName(TEXT("L_Intro_RiversHome"));
		Sequence.Chapter = FString(TEXT("2"));
		Sequence.Beat = FName(TEXT("R03"));
		Sequence.Mockup = FString(TEXT("03-investigation-board (mockup 03, Rivers at the board)"));
		Sequence.MusicCue = FName(TEXT("investigation"));
		Sequence.SubtitleBeat = FName(TEXT("R03"));
		Sequence.TotalFrames = 312;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("wide"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 72;
			Shot.CamStart = FVector(-200, -600, 300);
			Shot.CamEnd = FVector(200, -400, 250);
			Shot.TargetStart = FVector(1600, -650, 100);
			Shot.TargetEnd = FVector(1600, -650, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("BoardLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("board"));
			Shot.StartFrame = 72;
			Shot.EndFrame = 168;
			Shot.CamStart = FVector(1200, -300, 220);
			Shot.CamEnd = FVector(1400, -500, 200);
			Shot.TargetStart = FVector(1600, -650, 120);
			Shot.TargetEnd = FVector(1600, -650, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("BoardLamp 1.3"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("stills"));
			Shot.StartFrame = 168;
			Shot.EndFrame = 240;
			Shot.CamStart = FVector(1400, -800, 200);
			Shot.CamEnd = FVector(1500, -700, 180);
			Shot.TargetStart = FVector(1600, -650, 120);
			Shot.TargetEnd = FVector(1600, -650, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("BoardLamp 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("address"));
			Shot.StartFrame = 240;
			Shot.EndFrame = 312;
			Shot.CamStart = FVector(1000, 0, 250);
			Shot.CamEnd = FVector(1200, -300, 220);
			Shot.TargetStart = FVector(1600, -650, 100);
			Shot.TargetEnd = FVector(1600, -650, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("BoardLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Intro_Funeral"));
		Sequence.MapName = FName(TEXT("L_Intro_Funeral"));
		Sequence.Chapter = FString(TEXT("2"));
		Sequence.Beat = FName(TEXT("R02"));
		Sequence.Mockup = FString(TEXT("01-rainy-funeral.png"));
		Sequence.MusicCue = FName(TEXT("funeral"));
		Sequence.SubtitleBeat = FName(TEXT("R02"));
		Sequence.TotalFrames = 360;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("wide"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-1800, -900, 400);
			Shot.CamEnd = FVector(-1200, -600, 300);
			Shot.TargetStart = FVector(0, 0, 100);
			Shot.TargetEnd = FVector(0, 0, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("Overcast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("procession"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 600, 220);
			Shot.CamEnd = FVector(600, 300, 180);
			Shot.TargetStart = FVector(0, 0, 100);
			Shot.TargetEnd = FVector(0, 0, 100);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("Overcast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("casket"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(400, -300, 220);
			Shot.CamEnd = FVector(200, -150, 180);
			Shot.TargetStart = FVector(0, 0, 80);
			Shot.TargetEnd = FVector(0, 0, 80);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 1.8f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ChapelGlow 1.3"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("rivers"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 360;
			Shot.CamStart = FVector(-400, 300, 220);
			Shot.CamEnd = FVector(-200, 150, 190);
			Shot.TargetStart = FVector(0, 0, 160);
			Shot.TargetEnd = FVector(0, 0, 160);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("Overcast 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Josh_Convoy"));
		Sequence.MapName = FName(TEXT("L_Josh_Riverside"));
		Sequence.Chapter = FString(TEXT("10"));
		Sequence.Beat = FName(TEXT("J10.1"));
		Sequence.Mockup = FString(TEXT("04-death-squad-convoy.png"));
		Sequence.MusicCue = FName(TEXT("convoy"));
		Sequence.SubtitleBeat = FName(TEXT("J10.1"));
		Sequence.TotalFrames = 480;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("wheel"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(0, -1400, 300);
			Shot.CamEnd = FVector(0, -1200, 250);
			Shot.TargetStart = FVector(0, -1000, 120);
			Shot.TargetEnd = FVector(0, -1000, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("ConvoyHeadlights 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ram"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(200, -1400, 300);
			Shot.CamEnd = FVector(500, -1200, 250);
			Shot.TargetStart = FVector(500, -1000, 120);
			Shot.TargetEnd = FVector(500, -1000, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("handheld"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ConvoyHeadlights 1.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("flip"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(500, -1400, 350);
			Shot.CamEnd = FVector(750, -1200, 300);
			Shot.TargetStart = FVector(750, -1000, 150);
			Shot.TargetEnd = FVector(750, -1000, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("HelicopterSpot 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("defib"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(1000, -1200, 250);
			Shot.CamEnd = FVector(1000, -1100, 200);
			Shot.TargetStart = FVector(1000, -1000, 120);
			Shot.TargetEnd = FVector(1000, -1000, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 1.8f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("HelicopterSpot 1.8"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("gates"));
			Shot.StartFrame = 384;
			Shot.EndFrame = 480;
			Shot.CamStart = FVector(1200, -1400, 300);
			Shot.CamEnd = FVector(1500, -1200, 250);
			Shot.TargetStart = FVector(1500, -1000, 120);
			Shot.TargetEnd = FVector(1500, -1000, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("HelicopterSpot 1.6"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Josh_Elevator"));
		Sequence.MapName = FName(TEXT("L_Josh_Campus"));
		Sequence.Chapter = FString(TEXT("16"));
		Sequence.Beat = FName(TEXT("J16.2"));
		Sequence.Mockup = FString(TEXT("05-glass-elevator-shootout.png"));
		Sequence.MusicCue = FName(TEXT("elevator"));
		Sequence.SubtitleBeat = FName(TEXT("J16.2"));
		Sequence.TotalFrames = 480;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("doors"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 72;
			Shot.CamStart = FVector(1000, -400, 200);
			Shot.CamEnd = FVector(1100, -200, 220);
			Shot.TargetStart = FVector(1000, 0, 150);
			Shot.TargetEnd = FVector(1000, 0, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ElevatorGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("duck"));
			Shot.StartFrame = 72;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(900, 300, 250);
			Shot.CamEnd = FVector(1100, 200, 200);
			Shot.TargetStart = FVector(1000, 0, 120);
			Shot.TargetEnd = FVector(1000, 0, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("handheld"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("ElevatorGlow 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("muzzle"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 312;
			Shot.CamStart = FVector(1300, -300, 300);
			Shot.CamEnd = FVector(1200, 100, 250);
			Shot.TargetStart = FVector(1000, 0, 150);
			Shot.TargetEnd = FVector(1000, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("ElevatorGlow 2.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("floor"));
			Shot.StartFrame = 312;
			Shot.EndFrame = 408;
			Shot.CamStart = FVector(1100, 400, 220);
			Shot.CamEnd = FVector(1000, 200, 200);
			Shot.TargetStart = FVector(1000, 0, 300);
			Shot.TargetEnd = FVector(1000, 0, 300);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("ElevatorGlow 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("out"));
			Shot.StartFrame = 408;
			Shot.EndFrame = 480;
			Shot.CamStart = FVector(800, -200, 220);
			Shot.CamEnd = FVector(1000, 0, 200);
			Shot.TargetStart = FVector(1500, 0, 150);
			Shot.TargetEnd = FVector(1500, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Josh_Strangers"));
		Sequence.MapName = FName(TEXT("L_Josh_Riverside"));
		Sequence.Chapter = FString(TEXT("9"));
		Sequence.Beat = FName(TEXT("J09.1"));
		Sequence.Mockup = FString(TEXT("none yet — Josh meets Dylan, Charlie and Ava, who do not know him"));
		Sequence.MusicCue = FName(TEXT("hope"));
		Sequence.SubtitleBeat = FName(TEXT("J09.1"));
		Sequence.TotalFrames = 336;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("street"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(1000, 1000, 300);
			Shot.CamEnd = FVector(1200, 1200, 250);
			Shot.TargetStart = FVector(1500, 1500, 120);
			Shot.TargetEnd = FVector(1500, 1500, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("faces"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1300, 1300, 220);
			Shot.CamEnd = FVector(1400, 1400, 200);
			Shot.TargetStart = FVector(1500, 1500, 150);
			Shot.TargetEnd = FVector(1500, 1500, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ava"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 264;
			Shot.CamStart = FVector(1600, 1200, 220);
			Shot.CamEnd = FVector(1500, 1300, 200);
			Shot.TargetStart = FVector(1500, 1500, 150);
			Shot.TargetEnd = FVector(1500, 1500, 150);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Ava"));
			Shot.LightingCue = FString(TEXT("StreetOvercast 0.8"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("believe"));
			Shot.StartFrame = 264;
			Shot.EndFrame = 336;
			Shot.CamStart = FVector(1200, 1700, 250);
			Shot.CamEnd = FVector(1400, 1600, 220);
			Shot.TargetStart = FVector(1500, 1500, 120);
			Shot.TargetEnd = FVector(1500, 1500, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.2"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Josh_Unit14"));
		Sequence.MapName = FName(TEXT("L_Josh_Riverside"));
		Sequence.Chapter = FString(TEXT("8"));
		Sequence.Beat = FName(TEXT("J08.5"));
		Sequence.Mockup = FString(TEXT("none yet — ch. 8, the first real choice as Unit 14"));
		Sequence.MusicCue = FName(TEXT("confrontation"));
		Sequence.SubtitleBeat = FName(TEXT("J08.5"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("street"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(1000, 1000, 300);
			Shot.CamEnd = FVector(1200, 1200, 250);
			Shot.TargetStart = FVector(1500, 1500, 120);
			Shot.TargetEnd = FVector(1500, 1500, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("unit"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1300, 1300, 220);
			Shot.CamEnd = FVector(1400, 1400, 200);
			Shot.TargetStart = FVector(1500, 1500, 150);
			Shot.TargetEnd = FVector(1500, 1500, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("choice"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1600, 1200, 220);
			Shot.CamEnd = FVector(1500, 1300, 200);
			Shot.TargetStart = FVector(1500, 1500, 150);
			Shot.TargetEnd = FVector(1500, 1500, 150);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("StreetOvercast 0.8"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("cold"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(1200, 1700, 250);
			Shot.CamEnd = FVector(1400, 1600, 220);
			Shot.TargetStart = FVector(1500, 1500, 120);
			Shot.TargetEnd = FVector(1500, 1500, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("StreetOvercast 1.2"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Miami_Finale"));
		Sequence.MapName = FName(TEXT("L_Miami1989"));
		Sequence.Chapter = FString(TEXT("19 + E"));
		Sequence.Beat = FName(TEXT("J19.4"));
		Sequence.Mockup = FString(TEXT("06-miami-high-1989.png"));
		Sequence.MusicCue = FName(TEXT("miami"));
		Sequence.SubtitleBeat = FName(TEXT("J19.4"));
		Sequence.TotalFrames = 600;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("street"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 120;
			Shot.CamStart = FVector(-2000, 1000, 300);
			Shot.CamEnd = FVector(-1200, 600, 250);
			Shot.TargetStart = FVector(-1000, -1000, 100);
			Shot.TargetEnd = FVector(-1000, -1000, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MiamiSun 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("hallway"));
			Shot.StartFrame = 120;
			Shot.EndFrame = 264;
			Shot.CamStart = FVector(1500, 800, 250);
			Shot.CamEnd = FVector(2000, 400, 220);
			Shot.TargetStart = FVector(2500, -500, 160);
			Shot.TargetEnd = FVector(2500, -500, 160);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("MiamiSun 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("library"));
			Shot.StartFrame = 264;
			Shot.EndFrame = 408;
			Shot.CamStart = FVector(2000, -800, 280);
			Shot.CamEnd = FVector(2400, -600, 250);
			Shot.TargetStart = FVector(2500, -500, 160);
			Shot.TargetEnd = FVector(2500, -500, 160);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("YoungRivers"));
			Shot.LightingCue = FString(TEXT("LibraryLamp 0.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("slowmo"));
			Shot.StartFrame = 408;
			Shot.EndFrame = 552;
			Shot.CamStart = FVector(2200, -700, 260);
			Shot.CamEnd = FVector(2300, -600, 240);
			Shot.TargetStart = FVector(2500, -500, 160);
			Shot.TargetEnd = FVector(2500, -500, 160);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("MiamiSun 0.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("black"));
			Shot.StartFrame = 552;
			Shot.EndFrame = 600;
			Shot.CamStart = FVector(2300, -600, 240);
			Shot.CamEnd = FVector(2300, -600, 240);
			Shot.TargetStart = FVector(2500, -500, 160);
			Shot.TargetEnd = FVector(2500, -500, 160);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("MiamiSun 0.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Portal_Jump"));
		Sequence.MapName = FName(TEXT("L_Josh_Campus"));
		Sequence.Chapter = FString(TEXT("17"));
		Sequence.Beat = FName(TEXT("J17.4"));
		Sequence.Mockup = FString(TEXT("none yet — the portal spins up, the jump to 1989"));
		Sequence.MusicCue = FName(TEXT("ripple"));
		Sequence.SubtitleBeat = FName(TEXT("J17.4"));
		Sequence.TotalFrames = 480;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("lab"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(2000, -500, 300);
			Shot.CamEnd = FVector(2200, -200, 250);
			Shot.TargetStart = FVector(2500, 0, 150);
			Shot.TargetEnd = FVector(2500, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("LabGlow 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("portal"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(2300, 300, 250);
			Shot.CamEnd = FVector(2400, 100, 220);
			Shot.TargetStart = FVector(2500, 0, 200);
			Shot.TargetEnd = FVector(2500, 0, 200);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PortalCore 1.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("push"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(2400, -300, 220);
			Shot.CamEnd = FVector(2500, -100, 200);
			Shot.TargetStart = FVector(2500, 0, 120);
			Shot.TargetEnd = FVector(2500, 0, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Dylan"));
			Shot.LightingCue = FString(TEXT("PortalCore 1.8"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("jump"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(2500, 500, 250);
			Shot.CamEnd = FVector(2500, 200, 220);
			Shot.TargetStart = FVector(2500, 0, 150);
			Shot.TargetEnd = FVector(2500, 0, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("handheld"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("PortalCore 2.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("white"));
			Shot.StartFrame = 384;
			Shot.EndFrame = 480;
			Shot.CamStart = FVector(2500, 0, 220);
			Shot.CamEnd = FVector(2500, 0, 220);
			Shot.TargetStart = FVector(2500, 0, 150);
			Shot.TargetEnd = FVector(2500, 0, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PortalCore 2.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Rivers_Crackdown"));
		Sequence.MapName = FName(TEXT("L_Rivers_Office"));
		Sequence.Chapter = FString(TEXT("16"));
		Sequence.Beat = FName(TEXT("RV5B.3"));
		Sequence.Mockup = FString(TEXT("none yet — the office, the crackdown order, the signature"));
		Sequence.MusicCue = FName(TEXT("rivers"));
		Sequence.SubtitleBeat = FName(TEXT("RV5B.3"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("office"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-1800, -1200, 400);
			Shot.CamEnd = FVector(-1400, -800, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("desk"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 600, 250);
			Shot.CamEnd = FVector(1000, 300, 220);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("order"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("OfficeNight 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("window"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-800, 800, 250);
			Shot.CamEnd = FVector(-1000, 600, 220);
			Shot.TargetStart = FVector(-1000, 600, 150);
			Shot.TargetEnd = FVector(-1000, 600, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Rivers_Ledger"));
		Sequence.MapName = FName(TEXT("L_Rivers_Office"));
		Sequence.Chapter = FString(TEXT("18"));
		Sequence.Beat = FName(TEXT("RV7B.3"));
		Sequence.Mockup = FString(TEXT("none yet — the office, the ledger, the last night (RV7)"));
		Sequence.MusicCue = FName(TEXT("rivers"));
		Sequence.SubtitleBeat = FName(TEXT("RV7B.3"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("office"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-1800, -1200, 400);
			Shot.CamEnd = FVector(-1400, -800, 300);
			Shot.TargetStart = FVector(0, 0, 150);
			Shot.TargetEnd = FVector(0, 0, 150);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("desk"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1200, 600, 250);
			Shot.CamEnd = FVector(1000, 300, 220);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("ledger"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1000, -200, 220);
			Shot.CamEnd = FVector(900, 0, 200);
			Shot.TargetStart = FVector(800, 0, 120);
			Shot.TargetEnd = FVector(800, 0, 120);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("OfficeNight 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("window"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-800, 800, 250);
			Shot.CamEnd = FVector(-1000, 600, 220);
			Shot.TargetStart = FVector(-1000, 600, 150);
			Shot.TargetEnd = FVector(-1000, 600, 150);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("OfficeNight 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Severed_Line"));
		Sequence.MapName = FName(TEXT("L_Josh_Riverside"));
		Sequence.Chapter = FString(TEXT("11b"));
		Sequence.Beat = FName(TEXT("J11B.7"));
		Sequence.Mockup = FString(TEXT("11b-severed-line.png (no mockup yet — set-piece board)"));
		Sequence.MusicCue = FName(TEXT("war"));
		Sequence.SubtitleBeat = FName(TEXT("J11B.7"));
		Sequence.TotalFrames = 360;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("train"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(0, -2400, 400);
			Shot.CamEnd = FVector(500, -2400, 350);
			Shot.TargetStart = FVector(0, -2000, 200);
			Shot.TargetEnd = FVector(500, -2000, 200);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("TrainSparks 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("tear"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(500, -2400, 400);
			Shot.CamEnd = FVector(1000, -2400, 350);
			Shot.TargetStart = FVector(1000, -2000, 200);
			Shot.TargetEnd = FVector(1000, -2000, 200);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("TrainSparks 1.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("girder"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1250, -2400, 400);
			Shot.CamEnd = FVector(1500, -2400, 350);
			Shot.TargetStart = FVector(1500, -2000, 300);
			Shot.TargetEnd = FVector(1500, -2000, 300);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("handheld"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("GirderWorkLamp 1.5"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("collapse"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 360;
			Shot.CamStart = FVector(1750, -2400, 400);
			Shot.CamEnd = FVector(2000, -2400, 350);
			Shot.TargetStart = FVector(2000, -2000, 120);
			Shot.TargetEnd = FVector(2000, -2000, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("TrainSparks 0.3"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Sewer_Rise"));
		Sequence.MapName = FName(TEXT("L_Josh_Sewers"));
		Sequence.Chapter = FString(TEXT("14"));
		Sequence.Beat = FName(TEXT("J14.2"));
		Sequence.Mockup = FString(TEXT("none yet — down the manhole, the water rising"));
		Sequence.MusicCue = FName(TEXT("noir"));
		Sequence.SubtitleBeat = FName(TEXT("J14.2"));
		Sequence.TotalFrames = 360;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("manhole"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(1200, -500, 300);
			Shot.CamEnd = FVector(1400, -200, 250);
			Shot.TargetStart = FVector(1500, 0, 100);
			Shot.TargetEnd = FVector(1500, 0, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("SewerLamp 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("water"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(1600, 300, 220);
			Shot.CamEnd = FVector(1500, 100, 200);
			Shot.TargetStart = FVector(1500, 0, 80);
			Shot.TargetEnd = FVector(1500, 0, 80);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("SewerLamp 0.8"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("guide"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(1300, 500, 220);
			Shot.CamEnd = FVector(1500, 200, 200);
			Shot.TargetStart = FVector(1500, 0, 120);
			Shot.TargetEnd = FVector(1500, 0, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Charlie"));
			Shot.LightingCue = FString(TEXT("SewerLamp 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("rise"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 360;
			Shot.CamStart = FVector(1700, -300, 250);
			Shot.CamEnd = FVector(1500, -100, 220);
			Shot.TargetStart = FVector(1500, 0, 60);
			Shot.TargetEnd = FVector(1500, 0, 60);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("handheld"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("SewerLamp 0.6"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Trial1_Arrival"));
		Sequence.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		Sequence.Chapter = FString(TEXT("6"));
		Sequence.Beat = FName(TEXT("B01"));
		Sequence.Mockup = FString(TEXT("none yet — Trial 1, the alley, the portal dying behind you"));
		Sequence.MusicCue = FName(TEXT("trial1"));
		Sequence.SubtitleBeat = FName(TEXT("B01"));
		Sequence.TotalFrames = 384;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("portal"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, 3200, 400);
			Shot.CamEnd = FVector(-2300, 3400, 300);
			Shot.TargetStart = FVector(-2550, 3600, 100);
			Shot.TargetEnd = FVector(-2550, 3650, 100);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("PortalCore 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("alley"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(-2400, 2900, 250);
			Shot.CamEnd = FVector(-2600, 3100, 220);
			Shot.TargetStart = FVector(-2640, 3150, 120);
			Shot.TargetEnd = FVector(-2640, 3150, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("AlleyMoon 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("suits"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(-2500, 3300, 220);
			Shot.CamEnd = FVector(-2600, 3200, 200);
			Shot.TargetStart = FVector(-2640, 3150, 100);
			Shot.TargetEnd = FVector(-2640, 3150, 100);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = FName(TEXT("Josh"));
			Shot.LightingCue = FString(TEXT("AlleyMoon 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("caps"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-2200, 3600, 250);
			Shot.CamEnd = FVector(-2400, 3500, 220);
			Shot.TargetStart = FVector(-2550, 3650, 120);
			Shot.TargetEnd = FVector(-2550, 3650, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("AlleyMoon 0.8"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	{
		FEchoCinematicSpec Sequence;
		Sequence.SequenceId = FName(TEXT("LS_Trial2_Fire"));
		Sequence.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Sequence.Chapter = FString(TEXT("6b"));
		Sequence.Beat = FName(TEXT("T2B.6"));
		Sequence.Mockup = FString(TEXT("none yet — Trial 2 tenement fire (set-piece board)"));
		Sequence.MusicCue = FName(TEXT("war"));
		Sequence.SubtitleBeat = FName(TEXT("T2B.6"));
		Sequence.TotalFrames = 456;
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("street"));
			Shot.StartFrame = 0;
			Shot.EndFrame = 96;
			Shot.CamStart = FVector(-2000, -1000, 300);
			Shot.CamEnd = FVector(-1500, -500, 250);
			Shot.TargetStart = FVector(-1500, 0, 120);
			Shot.TargetEnd = FVector(-1500, 0, 120);
			Shot.FocalMm = 24.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("TenementDusk 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("tenement"));
			Shot.StartFrame = 96;
			Shot.EndFrame = 192;
			Shot.CamStart = FVector(-1800, 500, 250);
			Shot.CamEnd = FVector(-1500, 200, 220);
			Shot.TargetStart = FVector(-1500, 0, 150);
			Shot.TargetEnd = FVector(-1500, 0, 150);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("crane"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("TenementDusk 1.2"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("hall"));
			Shot.StartFrame = 192;
			Shot.EndFrame = 288;
			Shot.CamStart = FVector(-1700, -200, 220);
			Shot.CamEnd = FVector(-1500, -100, 200);
			Shot.TargetStart = FVector(-1500, 500, 120);
			Shot.TargetEnd = FVector(-1500, 500, 120);
			Shot.FocalMm = 50.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("HallSmoke 1.0"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("child"));
			Shot.StartFrame = 288;
			Shot.EndFrame = 384;
			Shot.CamStart = FVector(-1600, 800, 220);
			Shot.CamEnd = FVector(-1500, 600, 200);
			Shot.TargetStart = FVector(-1500, 500, 100);
			Shot.TargetEnd = FVector(-1500, 500, 100);
			Shot.FocalMm = 85.0f;
			Shot.FStop = 2.0f;
			Shot.Move = FName(TEXT("static"));
			Shot.FocusActor = NAME_None;
			Shot.LightingCue = FString(TEXT("HallSmoke 0.6"));
			Sequence.Shots.Add(Shot);
		}
		{
			FEchoCinematicShot Shot;
			Shot.Label = FName(TEXT("choice"));
			Shot.StartFrame = 384;
			Shot.EndFrame = 456;
			Shot.CamStart = FVector(-1200, 300, 250);
			Shot.CamEnd = FVector(-1500, 500, 220);
			Shot.TargetStart = FVector(-1500, 500, 120);
			Shot.TargetEnd = FVector(-1500, 500, 120);
			Shot.FocalMm = 35.0f;
			Shot.FStop = 2.8f;
			Shot.Move = FName(TEXT("dolly"));
			Shot.FocusActor = FName(TEXT("Rivers"));
			Shot.LightingCue = FString(TEXT("HallSmoke 1.0"));
			Sequence.Shots.Add(Shot);
		}
		Sequences.Add(Sequence.SequenceId, Sequence);
	}
	return Sequences;
}

TMap<FName, FEchoExistingSequence> FEchoCinematicData::BuildExisting()
{
	TMap<FName, FEchoExistingSequence> Existing;
	{
		FEchoExistingSequence ExistingSeq;
		ExistingSeq.SequenceId = FName(TEXT("LS_Prologue_Unveiling"));
		ExistingSeq.MapName = FName(TEXT("L_Prologue_Gala"));
		ExistingSeq.BuiltBy = FString(TEXT("sequence.py"));
		ExistingSeq.Frames = 768;
		ExistingSeq.Note = FString(TEXT("Gala reveal, 6 shots (settings.GALA_SHOTS)."));
		Existing.Add(ExistingSeq.SequenceId, ExistingSeq);
	}
	{
		FEchoExistingSequence ExistingSeq;
		ExistingSeq.SequenceId = FName(TEXT("LS_Ripple_Demo"));
		ExistingSeq.MapName = FName(TEXT("L_Riverside_Ripple"));
		ExistingSeq.BuiltBy = FString(TEXT("ripple.py"));
		ExistingSeq.Frames = 480;
		ExistingSeq.Note = FString(TEXT("Ripple tech demo."));
		Existing.Add(ExistingSeq.SequenceId, ExistingSeq);
	}
	{
		FEchoExistingSequence ExistingSeq;
		ExistingSeq.SequenceId = FName(TEXT("LS_Trial1_Flythrough"));
		ExistingSeq.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		ExistingSeq.BuiltBy = FString(TEXT("trial1_sequence.py"));
		ExistingSeq.Frames = 480;
		ExistingSeq.Note = FString(TEXT("Establishing flythrough, 4 shots."));
		Existing.Add(ExistingSeq.SequenceId, ExistingSeq);
	}
	{
		FEchoExistingSequence ExistingSeq;
		ExistingSeq.SequenceId = FName(TEXT("LS_Trial1_Shift"));
		ExistingSeq.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		ExistingSeq.BuiltBy = FString(TEXT("trial1_sequence.py"));
		ExistingSeq.Frames = 264;
		ExistingSeq.Note = FString(TEXT("History-edit swap A -> B, 11 s."));
		Existing.Add(ExistingSeq.SequenceId, ExistingSeq);
	}
	return Existing;
}
