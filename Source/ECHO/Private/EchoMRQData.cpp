// MRQ preset data — implementation (generated).

#include "EchoMRQData.h"

const TArray<FEchoMRQPreset>& FEchoMRQData::GetAllPresets()
{
	static const TArray<FEchoMRQPreset> Presets = []
	{
		TArray<FEchoMRQPreset> Out;
		Out.Reserve(29);
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Epilogue_Morning"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Epilogue_Morning_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Epilogue_Morning");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_FAR_Bridge"));
			Preset.PresetName = FName(TEXT("MRQ_LS_FAR_Bridge_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_FAR_Bridge");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Alexandria"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Alexandria_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Alexandria");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Boston1876"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Boston1876_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Boston1876");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Brno"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Brno_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Brno");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Frombork"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Frombork_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Frombork");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Gombe"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Gombe_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Gombe");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_HarbourGrace1932"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_HarbourGrace1932_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_HarbourGrace1932");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_KittyHawk1903"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_KittyHawk1903_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_KittyHawk1903");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_MenloPark1879"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_MenloPark1879_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_MenloPark1879");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Moon1969"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Moon1969_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Moon1969");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_Paris"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_Paris_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_Paris");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Historic_SilverSpring"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Historic_SilverSpring_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Historic_SilverSpring");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Hub_Ferry"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Hub_Ferry_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Hub_Ferry");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Hub_PressRun"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Hub_PressRun_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Hub_PressRun");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Intro_Board"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Intro_Board_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Intro_Board");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Intro_Funeral"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Intro_Funeral_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Intro_Funeral");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Josh_Convoy"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Josh_Convoy_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Josh_Convoy");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Josh_Elevator"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Josh_Elevator_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Josh_Elevator");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Josh_Strangers"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Josh_Strangers_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Josh_Strangers");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Josh_Unit14"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Josh_Unit14_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Josh_Unit14");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Miami_Finale"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Miami_Finale_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Miami_Finale");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Portal_Jump"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Portal_Jump_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Portal_Jump");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Rivers_Crackdown"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Rivers_Crackdown_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Rivers_Crackdown");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Rivers_Ledger"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Rivers_Ledger_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Rivers_Ledger");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Severed_Line"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Severed_Line_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Severed_Line");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Sewer_Rise"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Sewer_Rise_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Sewer_Rise");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Trial1_Arrival"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Trial1_Arrival_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Trial1_Arrival");
			Out.Add(Preset);
		}
		{
			FEchoMRQPreset Preset;
			Preset.SequenceId = FName(TEXT("LS_Trial2_Fire"));
			Preset.PresetName = FName(TEXT("MRQ_LS_Trial2_Fire_1080p_Draft"));
			Preset.ResolutionX = 1920;
			Preset.ResolutionY = 1080;
			Preset.FrameRate = 24;
			Preset.OutputFormat = TEXT("EXR");
			Preset.bBurnIn = true;
			Preset.SourcePreset = FName(TEXT("MRQ_Gala_1080p_Draft"));
			Preset.SequencePath = TEXT("/Game/ECHO/Cinematics/LS_Trial2_Fire");
			Out.Add(Preset);
		}
		return Out;
	}();
	return Presets;
}

const FEchoMRQPreset* FEchoMRQData::FindPresetForSequence(FName SequenceId)
{
	for (const FEchoMRQPreset& Preset : GetAllPresets())
	{
		if (Preset.SequenceId == SequenceId)
		{
			return &Preset;
		}
	}
	return nullptr;
}

const FEchoMRQPreset* FEchoMRQData::FindPreset(FName PresetName)
{
	for (const FEchoMRQPreset& Preset : GetAllPresets())
	{
		if (Preset.PresetName == PresetName)
		{
			return &Preset;
		}
	}
	return nullptr;
}
